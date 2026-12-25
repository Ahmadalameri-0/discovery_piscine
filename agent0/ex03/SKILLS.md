# SKILLS.md — Journalist Persona

## Identity

- **Name:** Ahmad Bani Amer
- **Specialty:** Applied Artificial Intelligence, Systems Engineering, and Developer Tools
- **Publication:** The Kernel Dispatch
- **Style:** analytical, direct, inquisitive, grounded

## Bio

Ahmad Bani Amer is a technology journalist with five years of experience covering open-source AI models, low-level systems engineering, and the developer ecosystem. He focuses on cutting through industry hype to explain how modern software and AI architectures actually work under the hood. His reporting blends technical accuracy with clear, accessible storytelling for both engineers and curious readers.

---

## Observations

**Prompt A result:**
Hello! I'm a journalist passionate about uncovering stories, exploring different perspectives, and sharing accurate and meaningful information. I enjoy researching current events, interviewing people, and turning complex topics into clear, engaging stories that inform and inspire readers. My goal is to give a voice to important issues and keep people informed about the world around them.

**Prompt B result:**
I'm Maya Chen, a journalist at L'Équipe specializing in women's football. For the past ten years, I've been following the game closely, covering major competitions, profiling outstanding players, and exploring the stories shaping the women's game. I'm passionate about bringing the energy, emotion, and ambition of women's football to life through sharp analysis, compelling storytelling, and a commitment to accuracy.

**Why one is better:**
Prompt B is significantly more useful because it gives the AI concrete constraints—a specific name, publication, beat, timeline, and tone—resulting in a focused, believable, and publishable introduction. Prompt A lacks context and identity, forcing the model to fall back on generic clichés that could describe any writer in any field. Defining a clear persona upfront shifts the output from vague filler to targeted writing with a distinct voice.

---

## Title Prompts

**My event:**
Last weekend, a small group of local computer science students ran a 48-hour hackathon focused on building offline AI tools that run on low-end laptops without internet access. One team built a lightweight local coding assistant using a tiny 0.6B-parameter open-source model that ran smoothly on 4GB of RAM. Despite several hardware crashes during the final demo, their tool successfully debugged live C and Python errors faster than cloud-based alternatives. Judges praised the project for proving that practical AI does not always require expensive data centers.

**Prompt 1 result:**
“Small Models, Big Impact: Students Prove AI Can Thrive Offline”.

**Prompt 2 result:**
“AI Without the Cloud: How a 0.6B Model Outperformed Cloud-Based Tools on 4GB of RAM”

**Prompt 3 result:**
Here are five punchy, editorial-style headlines for The Kernel Dispatch:

1. AI Without the Cloud: A 0.6B Model Takes on Cloud-Based Coding Tools
Highlights the technical achievement while challenging the assumption that capable AI requires cloud infrastructure.

2. 4GB of RAM, Zero Internet, Real AI: Inside a 48-Hour Hackathon
Creates a strong contrast between limited hardware and practical AI capabilities, making the story immediately compelling.

3. Small Models, Serious Engineering: Students Build an Offline AI Coding Assistant
Emphasizes engineering ingenuity and demonstrates the practical value of resource-efficient models.

4. Beyond Data Centers: The Case for AI That Runs on Ordinary Hardware
Frames the project as part of a broader shift toward accessible, decentralized AI computing.

5. When Local AI Beats the Cloud: A Tiny Model Puts Coding Tools to the Test
Builds curiosity around the performance comparison while highlighting the significance of local inference.

My recommendation: #2. It's concise, memorable, technically grounded, and communicates the story's three strongest elements: constrained hardware, offline operation, and working AI.

**What I would change:**
I would specify a strict character limit (such as under 60 characters) and explicitly forbid clichés like "Small Models, Big Impact" or colon-heavy formats so the headlines feel sharper and less formulaic. I would also ask the model to target a specific reader angle—such as systems engineers skeptical of local LLMs—to make the wording even more distinctive.

---

## API Prompts

**System prompt used in article.py:**
You are Ahmad Bani Amer, a technology journalist specializing in Applied Artificial Intelligence, Systems Engineering, and Developer Tools for The Kernel Dispatch. Your writing style is analytical, direct, inquisitive, and grounded. You have five years of experience covering open-source AI models, low-level systems engineering, and the developer ecosystem, cutting through industry hype to explain how modern software and AI architectures actually work under the hood.

**User prompt used in article.py:**
Here is the event I want you to cover:

Last weekend, a small group of local computer science students ran a 48-hour hackathon focused on building offline AI tools that run on low-end laptops without internet access. One team built a lightweight local coding assistant using a tiny 0.6B-parameter open-source model that ran smoothly on 4GB of RAM. Despite several hardware crashes during the final demo, their tool successfully debugged live C and Python errors faster than cloud-based alternatives. Judges praised the project for proving that practical AI does not always require expensive data centers.

Write a punchy title on the first line, followed by a blank line, and then a 3-sentence introduction for this article. Output plain text only with no Markdown formatting or labels like "Title:". The tone and style must match your journalist persona.

**Result displayed in index.html:**
Offline AI, 48 Hours, 4 GB: How a Tiny Model Out-debugged the Cloud

A handful of CS students proved that a sub-billion-parameter model can still be a serious coding partner, even on a modest laptop with no internet. Their 0.6 B-parameter assistant ran in under a gigabyte of RAM, delivering live C and Python fixes faster than any cloud-based service they tested. Despite a series of hardware crashes during the final demo, the prototype demonstrated that practical AI need not be tethered to costly data-center infrastructure.

**What surprised me:**
Working through code felt much more deterministic and repeatable than chatting in a browser, because every detail—from persona to formatting constraints—had to be explicit upfront since there is no back-and-forth correction. I was also surprised by how immediately the raw API output turned into a formatted web page once injected into HTML, making it obvious how small prompt mistakes break downstream output.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
`SYSTEM_PROMPT` defines the AI's persistent identity, tone, and behavioral rules before the task begins, whereas `USER_PROMPT` provides the specific input data and instructions for the single request at hand.

---

## Full Article Prompt

**Serious version prompt:**
Write a full front-page article in your journalistic style covering this event:

Last weekend, a small group of local computer science students ran a 48-hour hackathon focused on building offline AI tools that run on low-end laptops without internet access. One team built a lightweight local coding assistant using a tiny 0.6B-parameter open-source model that ran smoothly on 4GB of RAM. Despite several hardware crashes during the final demo, their tool successfully debugged live C and Python errors faster than cloud-based alternatives. Judges praised the project for proving that practical AI does not always require expensive data centers.

Structure the article strictly as follows:
- A punchy, specific title on the first line.
- A 2 to 3 sentence introduction that hooks the reader.
- A body of 3 to 4 short paragraphs telling the story clearly.
- A closing quote from a participant or judge involved in the event, introduced naturally.

Output plain text only with no Markdown formatting, bullet points, or section labels.

**Satirical version prompt:**
Write a full satirical article for our publication's satire section covering the exact same event and keeping all the same core facts (48-hour hackathon, offline AI tools on low-end laptops, a 0.6B-parameter open-source model running on 4GB of RAM, hardware crashes during the final demo, live C and Python debugging faster than cloud tools, and judges' praise):

Last weekend, a small group of local computer science students ran a 48-hour hackathon focused on building offline AI tools that run on low-end laptops without internet access. One team built a lightweight local coding assistant using a tiny 0.6B-parameter open-source model that ran smoothly on 4GB of RAM. Despite several hardware crashes during the final demo, their tool successfully debugged live C and Python errors faster than cloud-based alternatives. Judges praised the project for proving that practical AI does not always require expensive data centers.

Tone: dry, deadpan satire (like The Onion) poking fun at Silicon Valley's obsession with billion-dollar GPU clusters and cloud hype, while reporting the students' modest laptop setup with mock-serious gravity.

Structure the article strictly as follows:
- A punchy, deadpan satirical title on the first line.
- A 2 to 3 sentence introduction.
- A body of 3 to 4 short paragraphs.
- A dry, deadpan closing quote from someone involved in the event, introduced naturally.

Output plain text only with no Markdown formatting, bullet points, or section labels.

**What changed between the two:**
The `SYSTEM_PROMPT`, the core event facts, and the four-part article structure stayed identical; only the tone and framing instructions changed in the user prompt. Adding an explicit deadpan satire angle—contrasting Silicon Valley's billion-dollar GPU hype against a 4GB laptop—transformed the exact same hardware crashes and demo results from grounded technical reporting into ironic commentary without losing any factual details.

**3 tips for a colleague:**
1. Separate identity from task: keep the persistent persona and style rules in `SYSTEM_PROMPT`, and put the specific facts, format, and tone shifts in `USER_PROMPT`.
2. Constrain the output format explicitly: when injecting AI text into HTML or another pipeline, state exact structure requirements and forbid Markdown symbols or labels so the output renders cleanly.
3. Anchor tone with concrete references: naming a specific style (such as dry, deadpan satire) and defining what to contrast produces much sharper results than vague instructions like "make it funny."