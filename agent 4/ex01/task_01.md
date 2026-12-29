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