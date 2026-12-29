# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Test A produced a rigid, ATS-ready sheet with labeled fields and keywords that read like a dry database entry, whereas Test B felt human and engaging but added unrequested sections and placeholders like `[Company name]` and `[Salary range]`. When combined in Test C, the two personas pulled slightly against each other because the journalist voice wanted to expand each skill and responsibility with practical explanations while the HR constraints pushed for strict conciseness and fixed uppercase labels. Overall, Test C struck a much stronger balance than either test alone by keeping clean, scannable sections (`ROLE`, `TEAM & CONTRACT`, `WHAT YOU WILL DO`, `REQUIRED SKILLS`, `NICE TO HAVE`) while preserving a direct, grounded tone that makes the role sound real.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the HR structural constraints first—strictly enforcing the exact five uppercase section headers, plain-text layout, and zero extra commentary—and then applied the journalist's direct, hype-free voice inside those boundaries.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1, the AI crammed multiple details onto single pipe-separated lines to make room for extra narrative prose and a closing call-to-action, whereas in Step 2 it cut the extra prose and gave every required HR field (`Position`, `Team`, `Contract`, `Required`) its own clean line beneath a single opening hook. Making the hierarchy explicit matters because without a clear priority rule, the model guesses how to compromise between competing instructions, producing inconsistent layouts across runs.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure and ATS constraints should generally take priority in a job posting because if automated systems or recruiters cannot parse the core role details reliably, even the most engaging copy will never reach the right candidates.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose the core voice summary from my journalist `SKILLS.md` because it captures my direct, analytical, hype-free tone in a few concrete lines that translate cleanly from tech journalism to job postings.

**How the style reference changed the output (2 sentences):**
Compared to simply writing "be engaging" in the system prompt, the style reference steered the model away from generic HR buzzwords and toward concrete ownership language like "own a critical segment from day one." It also kept the pitch sharp and grounded inside the two-sentence limit without drifting into promotional fluff.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
What surprised me most was how naturally the French version preserved the exact direct, hype-free company voice—adapting terms like `CDI` and `dès le jour 1` idiomatically rather than translating word-for-word—while holding the four-part ATS structure intact across all three roles. I was also surprised that switching to a reasoning model with a tight `MAX_TOKENS` limit initially truncated or emptied the French postings during internal reasoning, showing that output budgets matter just as much as prompt clarity in multilingual generation.

**3 tips for consistent content across different inputs:**
1. **Lock the skeleton before tuning the voice:** Define exact section headers, line-1 rules, and sentence limits with an explicit priority rule so very different inputs (technical, creative, management) always land in the same scannable layout.
2. **Use a concrete style reference instead of vague adjectives:** Give the model a short excerpt of the real voice you want (few-shot) rather than saying "be engaging," so the tone stays unified whether the role is Backend Developer or Head of Customer Success.
3. **Adapt structural labels and token budgets for each language:** Explicitly localize section headers (such as `DÉTAILS :` and `PROFIL RECHERCHÉ :`) in the system prompt and allocate enough `MAX_TOKENS` headroom so longer languages or reasoning tokens never clip the output.