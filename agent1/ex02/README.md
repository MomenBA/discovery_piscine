# Format Tests

## Format A — Labeled fields

**System prompt used:**
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Result:**
PROFILE: Sophie Bernard is a customer support professional with 3 years of management experience and a Bachelor's degree in Business Administration.

STRENGTHS: Strong conflict resolution skills, experience with CRM tools, and fluent English communication.

WATCH OUT: No specific achievements, team size, or measurable customer satisfaction results provided.

## Format B — Bullet list

**System prompt used:**
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Result:**
- Candidate Name: Sophie Bernard.
- Professional Experience: 3 years as a Customer Support Manager.
- Key Skills: Conflict resolution, CRM tools, and fluent English communication.
- Education: Bachelor’s degree in Business Administration.
- Professional Summary: Experienced Customer Support Manager with 3 years of experience in customer service operations, conflict resolution, and CRM systems, supported by strong English communication skills and a Bachelor’s degree in Business Administration.

## Format C — One-line verdict

**System prompt used:**
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**
SHORTLIST: Sophie Bernard has 3 years of customer support management experience, strong conflict-resolution and CRM skills, fluent English, and a relevant Bachelor's degree in Business Administration.

## Recommendation

I recommend the labeled fields format because its consistent field names make candidate information easy for ATS software to identify and compare. It also keeps strengths and missing information clearly separated for the hiring committee.


## Prompt Template

USER_PROMPT_TEMPLATE includes a {candidate_profile} placeholder that the script replaces with each candidate's profile before sending the request. Unlike the single USER_PROMPT in article.py, this template can reuse the same request structure for multiple candidates.