## Tool 01

**Prompt used to generate tool_01.py:**

Create a complete Python script named tool_01.py.

Use task_01.md as the specification for what the tool must do. Use tool_template.py as the code structure. Keep its Groq API call, .env loading, error handling, and dashboard output injection.

The tool must:
- Ask me for the course or topic name.
- Let me enter study notes across multiple lines, and explain how I finish entering them.
- Send the notes to Groq with a system prompt based on task_01.md.
- Print the summary in the terminal.
- Insert the result into dashboard/index.html using the TOOL_01_OUTPUT markers from the template.
- Follow every constraint in task_01.md, including not inventing facts and flagging unclear notes.

Return only the complete Python code.

**What you had to fix and how many iterations it took:**

The first generated version had Python formatting problems, including missing indentation and incorrect special names. I asked the AI to regenerate the script with valid Python indentation and the correct `__file__` and `__name__` names. It worked after one correction iteration (two generated versions total).

**Why this tool is useful for you specifically (2 sentences):**

This tool turns my lecture notes into a clear summary that is easier to review. It also highlights important terms and gives me review questions based on my notes.

## Dashboard

**Prompt used to generate the dashboard design:**

Redesign the attached dashboard/index.html and dashboard/style.css as a polished personal AI toolkit dashboard. Keep all visible text in English.

Show my name as Momen and add a one-sentence tagline explaining that the toolkit summarizes my study notes and helps plan my study week.

Include a collection of six skills with one-line descriptions:
Journalist, HR Recruiter, Communications, Sales, Lecture Notes Summarizer, and Weekly Study Planner.

Add two tool cards:
- Lecture Notes Summarizer: turns lecture notes into a summary, important terms, and review questions.
- Weekly Study Planner: organizes tasks, deadlines, and available study time into a weekly plan.

Keep these exact markers inside the correct tool cards:
<!-- TOOL_01_OUTPUT_START -->
<!-- TOOL_01_OUTPUT_END -->
<!-- TOOL_02_OUTPUT_START -->
<!-- TOOL_02_OUTPUT_END -->

Use an accessible, responsive layout with readable text and a calm blue and white color scheme. Keep the relative link to style.css. Return the complete index.html and style.css, clearly labeled.

**Final reflection:**

This week I built two AI tools for tasks I do as a student. The Lecture Notes Summarizer turns notes into a summary, important terms, and review questions. The Weekly Study Planner organizes tasks around deadlines and the time I have available. I was surprised that clear instructions and constraints made such a difference to the results. I also learned how a Python script can send information to an AI and place its response in a dashboard. I plan to use the summarizer when reviewing lecture notes and the planner when organizing my study week. Building these tools helped me understand how an AI agent can follow instructions and take action to produce a useful result.