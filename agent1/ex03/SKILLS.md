# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
Alice Martin is a marketing professional with 5 years of experience. She specializes in SEO, copywriting, and project management, demonstrating a strong combination of digital marketing, content creation, and organizational skills. She may be a suitable candidate for roles such as Marketing Specialist, SEO Specialist, or Digital Marketing Manager.


**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience, specializing in SEO, copywriting, and project management. Demonstrates expertise in digital marketing and content creation.

**Why the system prompt approach is more reliable:**
The system prompt sets consistent rules for the AI before each candidate profile is processed. This makes summaries more predictable and easier for recruiters and ATS software to compare.
---

## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.


Result:
PROFILE: Sophie Bernard is a customer support professional with 3 years of management experience and a Bachelor's degree in Business Administration.

STRENGTHS: Strong conflict resolution skills, experience with CRM tools, and fluent English communication.

WATCH OUT: No specific achievements, team size, or measurable customer satisfaction results provided.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:

- Candidate Name: Sophie Bernard.
- Professional Experience: 3 years as a Customer Support Manager.
- Key Skills: Conflict resolution, CRM tools, and fluent English communication.
- Education: Bachelor’s degree in Business Administration.
- Professional Summary: Experienced Customer Support Manager with 3 years of experience in customer service operations, conflict resolution, and CRM systems, supported by strong English communication skills and a Bachelor’s degree in Business Administration.


**Format C — One-line verdict:**
System prompt used:

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

SHORTLIST: Sophie Bernard has 3 years of customer support management experience, strong conflict-resolution and CRM skills, fluent English, and a relevant Bachelor's degree in Business Administration.


**My recommendation to the hiring committee:**
I recommend the labeled fields format because its consistent field names make candidate information easy for ATS software to identify and compare. It also keeps strengths and missing information clearly separated for the hiring committee.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose this format because consistent labeled fields are easiest for ATS software to parse and compare across candidates.
---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
You are an HR recruiter preparing concise candidate cards for a hiring committee.
Use only information explicitly stated in the candidate profile. Do not infer or invent facts.
Return exactly this plain-text structure:
Name: [candidate name]
Role: [current or last role]
Skills:
- [skill 1]
- [skill 2]
- [skill 3]
Verdict: [one concise sentence]
Include no more than 3 skill bullets. If a field is missing or marked unknown, write "Not provided" for that field. If there is not enough information to assess the candidate, say so in the verdict.
Do not add greetings or extra commentary.

**User prompt template used in profile.py:**
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.

**What would happen without the system prompt:**
Without the system prompt, the AI might choose a different structure or length each time. It could also add unsupported details or omit important fields, making candidate cards harder to compare.

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
Candidate 2, Dr. Amina Osei, broke the prose format on the first run because the AI added "Verdict:" before the final sentence. I clarified that prose must not contain labels, and the rerun removed it.

**How I handled the incomplete profile:**
The third candidate had no usable information. The labeled version used "Not provided" for the name, role, and skills, then stated that there was not enough information to assess the candidate.

**How I adapted for the prose version (plot twist):**
I required exactly three plain-text sentences and explicitly banned labels such as "Verdict:", "Name:", "Role:", and "Skills:". The final version presents the same information as regular prose.


**3 rules for writing a robust system prompt:**
1. State the exact output structure and limits, such as the number of sentences or bullets.
2. Tell the AI to use only supplied facts and specify what to write when information is missing.
3. Name the extra content and labels that are not allowed, and make the rule clear for every input.
