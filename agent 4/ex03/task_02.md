## Tool 02

**Prompt used to generate tool_02.py:**

Create a complete Python script named tool_02.py.

Use task_02.md as the specification. Use tool_template.py as the code structure and keep its Groq API call, .env loading, error handling, and dashboard output injection.

The tool must:
- Ask me for my available study days and time, tasks, deadlines, and duration estimates when available.
- Create a realistic weekly study plan in the language of my input.
- Follow all constraints in task_02.md. Do not invent tasks, deadlines, availability, or durations.
- Print the plan in the terminal.
- Inject the result into dashboard/index.html using the TOOL_02_OUTPUT markers. Set TOOL_SECTION to TOOL_02_OUTPUT.
- Support Python 3 and multiline input.
- Return only the complete Python code inside one Python code block.

**How this prompt differed from the one I wrote in Exercise 01 and why:**

For this prompt, I specified the planner inputs more clearly: available study time, tasks, deadlines, and durations. I also stated that the script must use the TOOL_02_OUTPUT markers so its result appears in the correct dashboard card.

**How this tool complements the first one in your daily life (2 sentences):**

The first tool turns my lecture notes into summaries and review questions. This tool helps me plan when to study and complete assignments, so together they support both reviewing material and organizing my study time.

