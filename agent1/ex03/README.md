# Exercise 03 — Three Profiles, One Format

## Format Robustness

### Which Candidate Threatened the Format
Candidate 3 (`unknown`) was the edge case designed to break a rigid template because its name, role, experience, and skills were all `unknown`. A system prompt that only describes the happy path would either cause the model to invent details, omit required sections, or return an unstructured apology that breaks the card grid in `index.html`.

### How I Handled the Incomplete Profile
I extended `SYSTEM_PROMPT_LABELED` with an explicit fallback rule: never invent or assume missing data, keep the exact `CANDIDATE`, `SKILLS`, and `VERDICT` structure intact, use `Not provided` for missing fields (with `- Not provided` as a single skill bullet), and use the one-sentence verdict to flag that the profile is incomplete and requires follow-up before evaluation.

### How I Adapted the System Prompt for the Prose Version
To satisfy the legal requirement removing labeled fields from official HR documents, I created `SYSTEM_PROMPT_PROSE` carrying the exact same three pieces of information (identity/role, up to three skills, and a one-sentence verdict) plus the same missing-data safeguard, while explicitly forbidding field names, colons as labels, bullet points, lists, and Markdown formatting so every card renders as 2 to 3 plain prose sentences.
