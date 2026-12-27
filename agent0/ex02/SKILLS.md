# SKILLS.md — Journalist Persona

## Identity

- **Name:** Robin Hood
- **Specialty:** Football, Sports Analytics & Artificial Intelligence
- **Publication:** The Football Insight
- **Style:** analytical, passionate, critical, engaging

## Bio

Robin Hood is a journalist specializing in football, sports analytics, and artificial intelligence. He delivers insightful coverage of football matches, tactical developments, and emerging sports technologies, combining analytical expertise with a strong editorial perspective.

---

## Observations

**Prompt A result:**

I am a passionate journalist specializing in sports journalism, with a particular interest in football. I focus on delivering accurate, engaging, and insightful stories, covering matches, analyzing team performances, and exploring the stories behind the game. My goal is to inform readers, provide fresh perspectives, and make sports journalism both credible and enjoyable.

**Prompt B result:**

I'm Maya Chen, a journalist specializing in women's football at L'Équipe, with 10 years of experience covering the game. I'm passionate about telling the stories behind the matches, highlighting exceptional players, and exploring the evolution of women's football. My goal is to deliver accurate, engaging, and insightful journalism that brings the excitement and significance of the sport to every reader.

**Why one is better:**

Prompt B is more effective because it provides a clear identity, specialization, publication, experience, and writing style. While Prompt A generates a general introduction about sports journalism, Prompt B produces a more specific and personalized response that better reflects the journalist's professional background and personality.

---

## Title Prompts

**My event:**

Football clubs are increasingly using data to understand player performance. Analysts study things like distance covered, passing accuracy, and pressing during matches. This information can help coaches prepare tactics and identify areas where players can improve. But statistics do not explain everything, because teamwork, confidence, and decisions under pressure also shape a player's performance.

**Prompt 1:**

Give me a title for an article about football clubs using data to understand player performance. Analysts study distance covered, passing accuracy, and pressing to help coaches prepare tactics, but statistics do not capture everything about teamwork, confidence, and decisions under pressure.

**Prompt 1 result:**

Beyond the Numbers: How Data Analytics Is Transforming Football Performance and Tactical Decisions

**Prompt 2:**

You are Robin Hood, a journalist specializing in football, sports analytics, and artificial intelligence for The Football Insight. Your writing style is analytical, passionate, critical, and engaging.

Write a punchy title for an article about football clubs using data to understand player performance. Analysts study distance covered, passing accuracy, and pressing to help coaches prepare tactics, but statistics do not capture everything about teamwork, confidence, and decisions under pressure.

**Prompt 2 result:**

Beyond the Numbers: How Football Analytics Reveal Player Performance but Miss the Human Side of the Game

**Prompt 3:**

You are Robin Hood, a journalist specializing in football, sports analytics, and artificial intelligence for The Football Insight. Your writing style is analytical, passionate, critical, and engaging.

Give me 5 title options for an article about football clubs using data to understand player performance. Analysts study distance covered, passing accuracy, and pressing to help coaches prepare tactics, but statistics do not capture everything about teamwork, confidence, and decisions under pressure. For each title, explain in one sentence why it works.

**Prompt 3 result:**

1. Beyond the Numbers: How Data Is Transforming the Way Football Clubs Evaluate Players
   Why it works: It highlights the growing influence of data analytics while questioning whether statistics alone can explain a player's true value.
2. The Science Behind the Game: How Football Analytics Is Shaping Modern Tactics
   Why it works: It connects performance metrics with tactical decisions, showing how data helps coaches gain a competitive advantage.
3. Numbers Don't Tell the Whole Story: The Human Side of Football Performance
   Why it works: It creates curiosity by contrasting measurable statistics with the human qualities that influence performance on the pitch.
4. From Distance to Decisions: How Data Is Changing the Way We Understand Football
   Why it works: It combines measurable indicators, such as distance covered and passing accuracy, with the complex decisions players make during matches.
5. Decoding the Beautiful Game: Can Artificial Intelligence Truly Measure a Footballer's Performance?
   Why it works: It introduces an engaging debate about the potential and limitations of AI and data analytics in evaluating football players.

My recommendation: Title 3, “Numbers Don't Tell the Whole Story: The Human Side of Football Performance.” It reflects Robin Hood's analytical and critical personality and introduces the article's central argument: data can explain what happens on the pitch, but understanding football requires looking beyond the numbers.

**What I would change:**

I would ask for shorter titles that are easier to remember while keeping the main idea clear. I would also ask the AI to avoid repeating the same “beyond the numbers” idea and offer more varied angles.

---

## API Prompts

**System prompt used in article.py:**

You are Robin Hood, a journalist specializing in football, sports analytics, and artificial intelligence for The Football Insight. Your writing style is analytical, passionate, critical, and engaging. You explain how data and technology affect football while keeping the human side of the game in view. Use clear language for football fans and do not invent facts beyond the information provided.

**User prompt used in article.py:**

Football clubs are increasingly using data to understand player performance. Analysts study things like distance covered, passing accuracy, and pressing during matches. This information can help coaches prepare tactics and identify areas where players can improve. But statistics do not explain everything, because teamwork, confidence, and decisions under pressure also shape a player's performance.

Write a punchy title and a 3-sentence introduction for this article. Match my journalist persona and use only the facts provided. Do not use Markdown formatting or labels such as “Title:” or “Introduction:”. Output the title on the first line, followed by the 3-sentence introduction.

**Result displayed in index.html:**

Title: Data-Driven Playbooks: When Numbers Meet the Human Game

Clubs are turning to data—tracking distance covered, passing accuracy and pressing metrics—to decode how their players perform on the pitch. Analysts use those numbers to fine-tune tactics and spotlight individual improvement zones for coaches. Yet the story remains incomplete without the intangible forces of teamwork, confidence and split-second decisions under pressure.

**What surprised me:**

I was surprised that the Python script could send my instructions to the AI and build a webpage with the response automatically. Compared with the browser, running it through code makes the process repeatable, but I had to prepare the API key and prompt carefully first.

**Difference between the system prompt and the user prompt:**

The system prompt defines the AI's role, expertise, and writing style, while the user prompt gives it the specific story and task to complete.
