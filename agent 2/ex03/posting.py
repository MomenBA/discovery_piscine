"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 900
SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def generate_html(postings: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """Generate the page with English and Arabic job postings."""
    html_postings = []

    for posting_content in postings:
        lines = posting_content.split("\n")
        label = lines[0].strip()
        content_lines = lines[1:]

        is_arabic = "Arabic version" in label
        lang_code = "ar" if is_arabic else "en"
        direction = "rtl" if is_arabic else "ltr"

        formatted_lines = "\n".join(
            f"                <p>{line.strip()}</p>" if line.strip()
            else "                <br>"
            for line in content_lines
        )

        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{label}</div>\n'
            f'            <div lang="{lang_code}" dir="{direction}">\n'
            f'{formatted_lines}\n'
            f'            </div>\n'
            f'        </div>'
        )

    all_postings = "\n\n".join(html_postings)
    html = HTML_TEMPLATE.replace(HTML_JOBS_PLACEHOLDER, all_postings)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(postings)} posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications writer creating clear, engaging job postings.

Write every posting using these sections in this order:
Title: A concise title that makes the role sound worth applying for.
Company pitch: One or two sentences about the team, role, or project, using only facts from the job brief.
Role details: State the contract type, work arrangement or location, start date, and salary when provided in the job brief. Do not omit provided details or invent missing ones.
Requirements: List the required qualifications and nice-to-have qualifications separately. Keep each item short and easy to scan.
Closing: One sentence that gives the reader a reason to apply.

Include all material facts provided in the job brief. Do not invent company benefits, responsibilities, qualifications, or other facts. Do not infer company attributes from preferred candidate qualifications; for example, a preference for experience at a scaling startup does not mean the employer is scaling.
Write in plain text. Do not use Markdown symbols, tables, or extra introductory or concluding text.
If the writing style conflicts with the required structure or factual accuracy, prioritize the structure and accuracy while keeping the wording engaging.
Do not infer facts about the employer from preferred candidate qualifications. Do not describe the company as scaling or the work arrangement as flexible unless the job brief says so explicitly.
"""
SYSTEM_PROMPT_AR = SYSTEM_PROMPT + """

Write the complete posting in clear, professional Modern Standard Arabic.
Use these section labels in this order:
العنوان:
نبذة عن الشركة:
تفاصيل الوظيفة:
المتطلبات:
المطلوب:
يفضل:
الخاتمة:

Include every detail provided in the job brief, including contract type, work arrangement or location, start date, salary, team, required qualifications, and nice-to-have qualifications. Translate "Role details" as "تفاصيل الوظيفة".
Use the same job facts and section order in the Arabic and English versions.
Do not invent or omit job details.
Keep standard technical names such as Python, Go, REST APIs, Docker, Kubernetes, and Figma in English.
Write a complete closing sentence.
"""

STYLE_REFERENCE = """
Robin Hood is a journalist specializing in football, sports analytics, and artificial intelligence. He delivers insightful coverage of football matches, tactical developments, and emerging sports technologies, combining analytical expertise with a strong editorial perspective.

Style: analytical, passionate, critical, and engaging.
"""

USER_PROMPT_TEMPLATE = """
Write one job posting in {language} using the job brief below:

{job_brief}

Follow the structure and style in your system instructions.
Preserve all provided job details.
Return only the complete posting in plain text.

"""


# ============================================================
# Run
# ============================================================

def response_is_complete(text: str, language: str) -> bool:
    content = " ".join(text.casefold().split())
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not content or not lines:
        return False

    if language == "Arabic":
        label_groups = [
            ("العنوان", "عنوان", "المسمى الوظيفي"),
            ("نبذة", "مقدمة", "عرض"),
            ("المتطلبات", "متطلبات", "المطلوب", "المؤهلات"),
            ("الخاتمة", "الإغلاق", "الختام"),
        ]
    else:
        label_groups = [
            ("title", "job title"),
            ("company pitch", "company overview", "company"),
            ("requirements", "qualifications", "required skills"),
            ("closing", "call to action"),
        ]

    has_all_sections = all(
        any(label in content for label in group)
        for group in label_groups
    )
    final_line = lines[-1]
    has_complete_ending = (
        len(final_line) >= 20
        and final_line.endswith((".", "!", "?", "؟", "۔"))
    )
    return has_all_sections and has_complete_ending


if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    style_context = "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    system_prompts = [
        ("English", SYSTEM_PROMPT.strip() + style_context),
        ("Arabic", SYSTEM_PROMPT_AR.strip() + style_context),
    ]

    postings = []

    for job_number, job_brief in enumerate(jobs, start=1):
        for language, system_prompt in system_prompts:
            print(f"  Processing job {job_number}/{len(jobs)} in {language}...")
            user_prompt = USER_PROMPT_TEMPLATE.format(
                job_brief=job_brief,
                language=language,
            )

            result = ""
            for attempt in range(3):
                prompt_to_send = user_prompt
                if attempt > 0:
                    if language == "Arabic":
                        prompt_to_send += (
                            " Rewrite the complete posting in Arabic. "
                            "Include these sections in order: العنوان، نبذة عن الشركة، المتطلبات، المطلوب، يفضل، الخاتمة. "
                            "Do not omit any provided job detail. Complete every sentence and end the closing with punctuation."
                        )
                    else:
                        prompt_to_send += (
                            " Rewrite the complete posting in English. "
                            "Include these sections in order: Title, Company pitch, Requirements, Required, Nice to have, Closing. "
                            "Do not omit any provided job detail. Complete every sentence and end the closing with punctuation."
                        )

                result = call_ai(system_prompt, prompt_to_send)
                if response_is_complete(result, language):
                    break
                if attempt < 2:
                    print(f"  Empty or incomplete response; retrying ({attempt + 1}/2)...")

            if not result.strip():
                raise RuntimeError(
                    f"Empty posting for job {job_number} in {language} after retries."
                )
            if not response_is_complete(result, language):
                print("  Warning: response still appears incomplete; saving it for review:")
                print(result)

            postings.append(f"Job {job_number} - {language} version\n{result}")

    generate_html(postings)
