# Agentic 3x0 — Exercise 00

## Data vs Invention

### Test A — no data

**Prompt:**

You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.

**Result:**

Hi [Prospect Name],

I hope you're doing well.

I'm reaching out to introduce our software solutions, designed to help healthcare organizations streamline operations, improve workflow efficiency, and enhance patient experiences.

I'd love to learn more about your organization's current challenges and explore how we could support your goals.

Would you be available for a brief 15-minute call next week?

Best regards,  
[Your Name]  
Sales Representative  
[Company Name]

### Test B — with real data

**Prompt:**

You are a sales representative at a software company.
Here is the profile of a prospect:
Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.
Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.

**Result:**

Hi Sophie,

I hope you're doing well.

I noticed that MediCare Solutions currently relies on Excel and paper-based patient records, which can create a heavy manual workload and make centralized data management challenging.

As Operations Manager, you may be looking for ways to streamline these processes, especially with your Q3 audit approaching.

I'd love to introduce you to how our software solutions could help simplify patient data management and reduce manual work.

Would you be available for a brief conversation to explore this?

Best regards,  
Sales Representative

# Exercise 01

## Reading the Room

### Step 2 — without the system prompt

Dear Sophie,

I noticed that MediCare Solutions currently relies on Excel and paper-based patient records to manage data.
With 120 employees, a centralized system could help reduce manual workload and improve data management.
I understand you're looking for a solution before your Q3 audit.
Would you be open to discussing how we could help?
Best regards,

### Step 3 — with the system prompt

Hi Sophie,

I noticed MediCare Solutions currently relies on Excel and paper-based patient records to manage patient information.
With 120 employees, the lack of a centralized patient data system may contribute to a heavy manual workload.
We understand you're looking for a solution before your Q3 audit.
I'd welcome the opportunity to discuss how we could help address these challenges.

Best regards,
Sales Representative

# Exercise 02

## First Email

### SYSTEM_PROMPT

You are a professional sales representative at a software company.
Write a concise, warm, personalized outreach email using only the client's profile.
Do not invent or assume any client information, needs, outcomes, or product capabilities.
Address the email to the contact by name when a name is provided.
Reference at least two specific details from the profile.
Keep the email between 5 and 8 lines.
End with a clear, polite call to action.
Do not claim that our company has helped similar clients or achieved results.
Do not describe product features or benefits unless they appear in the client profile.
Write a complete email. Never end mid-sentence.
Output exactly 5 non-empty lines:
1. Greeting with the contact's name.
2. A sentence using specific profile details.
3. A second sentence using specific profile details.
4. A clear, polite call to action.
5. Sign-off.
Do not add blank lines or any text outside the email.
Never invent the sender's name or a meeting date.
Sign off as "Sales Representative".
Ask whether the contact is open to a brief conversation without suggesting a specific date.

### USER_PROMPT_TEMPLATE

Use the client profile below to write a personalized outreach email.

Client profile:
{client_profile}

Follow all system instructions. Use only facts stated in the profile.

# Exercise 03

## Three Clients No Excuses

The third client was the hardest to write for because the profile lists the company, industry, size, tools, and pain point as unknown. The email had to acknowledge that the profile was incomplete and invite the contact to share current information without guessing.

System prompt addition for outdated data:

Treat profile details as possibly outdated.
When referring to a current role, tool, pain point, or timeline, acknowledge naturally that it may have changed.
Invite the contact to correct or update the information in a natural way.
Do not apologize or add a disclaimer.
Do not invent updated information.
Keep the email concise and complete.