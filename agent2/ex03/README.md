# Exercise 00 — Same Job, Different Voices

## Persona Combination Tests

### Test A — HR Style Only

Job Title: Junior Web Developer

Department/Team: Product Team (4 people)

Employment Type: Full-time

Work Arrangement: Remote possible

Experience Level: Junior

Job Summary: The Junior Web Developer will join a 4-person Product Team to build and maintain web pages and interfaces.

Responsibilities:
- Develop web pages using HTML, CSS and JavaScript
- Maintain and update existing web interfaces
- Test and fix front-end bugs
- Collaborate with Product Team members on new features

Required Skills:
- HTML
- CSS
- JavaScript (basic)

Preferred Skills:
- React
- Figma

Application Instructions: Submit your CV through this posting. Links to a portfolio or GitHub profile are optional.

Keywords: Junior Web Developer, Front-End Developer, HTML, CSS, JavaScript, React, Figma, Web Development, Remote, Full-time

---

### Test B — Journalist Style Only

**Junior Web Developer**
Product team · Full-time · Remote possible

We're looking for a junior web developer to join our four-person product team at [Company name]. On a team this size, your work is visible and your questions get heard. It's a good place to turn solid fundamentals into real experience building for the web.

**What you'll do**
- Build and maintain web pages and interface components with HTML, CSS and JavaScript
- Turn designs into responsive layouts that work across browsers and screen sizes
- Find and fix bugs, and test your changes before they ship
- Work with the rest of the team to plan, review and improve features

**What you need**
- A working knowledge of HTML and CSS
- Basic JavaScript: you can handle events, update the page and follow your way through someone else's code
- Curiosity, and the willingness to ask when you're stuck
- An openness to feedback on your code

**Nice to have**
- React
- Figma

You don't need either one to apply.

**The details**
- Contract: Full-time
- Location: [Office location], with remote work possible
- Salary: [Salary range]

**How to apply**
Send your CV and a link to something you've built to [email address] by [closing date]. A personal site, a class project or a GitHub repository all count. Add a few lines about what you made and what you'd do differently now.

---

### Test C — Both Combined

ROLE
Junior Web Developer

TEAM & CONTRACT
Product team of 4
Full-time, remote possible

WHAT YOU WILL DO
In a team of four, your work doesn't vanish into a large engineering org. You will build and fix the parts of the product people see and click, and learn why they break.
- Build and update web pages and interface components with HTML, CSS and JavaScript
- Turn designs and feature requests into working screens
- Track down layout and front-end bugs, fix them and check that the fix holds
- Test your work across screen sizes and browsers
- Work with teammates to clarify what a feature should do before and while you build it
- Ask questions when a task is unclear, and explain what you tried when you're stuck

REQUIRED SKILLS
- HTML: you can structure a page clearly and meaningfully
- CSS: you can build a layout that holds up on different screen sizes
- Basic JavaScript: you can handle user actions, update page content and read your own errors

NICE TO HAVE
- React: familiarity with components and state
- Figma: you can read a design file and pull out spacing, type and colors

---

## Instruction Hierarchy

### Step 1 - Conflicting Instructions (No Priority Rule)

**System prompt:**
> You are writing a job posting. Follow both of these instructions:
> - HR constraint: Write a maximum of 5 lines total. Keep it short, structured, and scannable for an ATS.
> - Journalist constraint: Write a compelling, vivid, non-corporate opening sentence that hooks the reader and makes them want to apply, and describe the role with rich, engaging detail.
> Never add greetings or extra commentary.

**Result:**
> **Turn “I’m stuck” into “I’m staying”: be the voice our customers are glad to hear.**
> **Customer Success Manager** | Sales and Support team of 8 | Full-time, on-site
> **The role:** Guide customers from first questions to lasting confidence, untangling problems and keeping every conversation and next step alive in the CRM.
> **Required:** Strong communication skills | CRM experience | Fluent English
> **Apply now** and help make “they really looked after us” something customers say often.

---

### Step 2 — Explicit Priority Rule (HR Structure First)

**System prompt:**
> You are writing a job posting. Follow both of these instructions:
> - HR constraint: Write a maximum of 5 lines total. Keep it short, structured, and scannable for an ATS.
> - Journalist constraint: Write a compelling, vivid, non-corporate opening sentence that hooks the reader and makes them want to apply.
>
> PRIORITY RULE: The HR structure and strict 5-line maximum ALWAYS take priority over style. If the engaging tone risks exceeding 5 lines or breaking the scannable structure, cut the prose first and never exceed 5 lines.
> Never add greetings or extra commentary.

**Result:**
> Somewhere, a customer is about to give up, and you’re the voice that turns “I’m done” into “I’m staying.”
> **Position:** Customer Success Manager
> **Team:** Sales and Support (8 people)
> **Contract:** Full-time, on-site
> **Required:** Communication skills, CRM experience, fluent English

---

## First Posting

### SYSTEM_PROMPT
> You are a communications specialist writing job postings that combine an engaging editorial voice with strict ATS-ready structure.
>
> Every posting MUST follow this exact 4-part layout in plain text:
> 1. Line 1 (Title): A compelling, role-specific title that makes the job sound worth applying for. Put ONLY the title on line 1 with no label prefix.
> 2. Company Pitch: Maximum 2 sentences explaining the mission, team context, and real impact of the role—written directly without corporate clichés.
> 3. Structured Requirements: Use exact uppercase section headers with clean hyphen (-) bullet points:
>    DETAILS:
>    - Team, contract type, start date, and salary/location info from the brief
>    REQUIRED:
>    - Concise, scannable bullet points for every required skill/experience
>    NICE TO HAVE:
>    - Concise bullet points for preferred skills
> 4. Closing Sentence: Exactly one strong final sentence giving the candidate a concrete reason to act now.
>
> PRIORITY RULE (Hierarchy):
> - Structure, section order, length limits (max 2-sentence pitch, 1-sentence closing), and ATS scannability ALWAYS take priority over stylistic flourish.
> - If the editorial voice risks breaking the structure, adding extra sections, or exceeding length limits, trim the prose first.
>
> Strict formatting rules:
> - Plain text only. Never use Markdown formatting (no **, *, #, or tables).
> - Never invent details, placeholders (like [Company Name]), greetings, or commentary outside the posting.
> - Imitate the direct, analytical, hype-free voice shown in the Style reference below.

### STYLE_REFERENCE
> Voice & Persona Reference (from Journalist SKILLS.md — Ahmad Bani Amer, The Kernel Dispatch):
> Analytical, direct, inquisitive, and grounded. Cuts through industry hype and corporate buzzwords to explain how systems, teams, and work actually operate under the hood. Prefers concrete details and real ownership over vague promises—clear, sharp sentences that respect the reader's intelligence.

### Why STYLE_REFERENCE Works Better Than a Style Description
Writing a style instruction inside `SYSTEM_PROMPT` forces the AI to guess what abstract adjectives like "engaging" or "professional" mean, whereas `STYLE_REFERENCE` uses few-shot modeling to anchor the model to a real voice excerpt. A concrete example removes ambiguity about vocabulary, rhythm, and tone, producing much more consistent copy across different runs and job briefs.

---

## Publish It

### Which Job Was Hardest to Adapt
**Brand Designer** was the hardest role to adapt to the combined analytical-editorial and ATS-structured style. Unlike Backend Developer (which naturally fits concrete systems language like rebuilding a data pipeline) or Head of Customer Success (which centers on measurable growth and processes), a creative brand role easily drifts into vague marketing clichés—so keeping the pitch grounded in concrete ownership ("shape the system from concept to rollout") required relying heavily on `STYLE_REFERENCE` and the strict 2-sentence cap.

### What Changed in the System Prompt for the French Version
To produce the French version alongside the English postings, I duplicated `SYSTEM_PROMPT_EN` into `SYSTEM_PROMPT_FR` while keeping the exact same `STYLE_REFERENCE` and hierarchy rules. In `SYSTEM_PROMPT_FR`, I instructed the model to write natural, idiomatic French (rather than literal translation), localized the mandatory uppercase headers to `DÉTAILS :`, `PROFIL RECHERCHÉ :`, and `ATOUTS :`, updated `posting.py` and `HTML_TEMPLATE` to render both language sections separately, and raised `MAX_TOKENS` from `600` to `2048` so reasoning tokens would not truncate the French outputs.