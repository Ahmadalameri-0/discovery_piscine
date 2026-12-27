# SKILLS.md — HR Recruiter

## System Prompt Observations

**Test A result (everything in one message):**
> **Candidate summary: Alice Martin**
>
> Alice Martin is a marketing professional with five years of experience and skills in SEO, copywriting and project management. That mix suggests she could both produce search-focused content and coordinate the work around it, making her a potential fit for content marketing, SEO or marketing coordinator/manager roles.
>
> **Strengths**
> - **SEO and copywriting:** a complementary pair for organic growth and content work
> - **Project management:** useful for running campaigns and working across teams
>
> **To explore in a screening call**
> - What measurable results has she delivered, such as traffic, rankings, leads or conversions?
> - Which industries, company sizes and channels has she worked in?
> - What has she managed: budgets, timelines, people or vendors?
> - Which SEO, analytics and project tools does she use?
> - What role, level and salary is she looking for?
>
> **Recommendation:** Worth a screening call if the role centres on content or SEO. A final assessment needs her work history, achievements and the job description. If you send those, I can assess her fit against the requirements.

**Test B result (with system prompt):**
> Alice Martin is a marketing professional with 5 years of experience. Her skills include SEO, copywriting, and project management.

**Why the system prompt approach is more reliable:**
The system prompt stripped away headings, bullet lists, screening questions, and unrequested recommendations, producing a clean two-sentence plain-text summary. Without a system prompt, the model improvised its own layout and commentary, which would vary unpredictably across dozens of candidates. Separating persistent rules into the system prompt ensures consistent, ATS-ready output on every run.

## Chosen Approach

Separating instructions into a dedicated system prompt changed the output from an unpredictable, multi-section write-up into a concise, plain-text summary that strictly followed every constraint. This separation is essential when processing dozens of candidate profiles because it locks the structure and tone upfront, guaranteeing uniform results that both an ATS and a hiring committee can rely on.


---

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor’s degree in Business Administration.
STRENGTHS: She combines conflict resolution, CRM tool knowledge and fluent English with management experience, a strong mix for leading customer-facing work.
WATCH OUT: Her application gives no measurable results or team size (such as customer satisfaction scores, resolution times or number of direct reports), so the scope and impact of her management can’t be judged.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- **Profile:** Sophie Bernard brings 3 years of customer support management experience and a Bachelor’s degree in Business Administration.
- **Strengths:** Her conflict resolution, CRM and fluent English skills suit a customer-facing leadership role.
- **Best-fit roles:** Consider her for Customer Support Manager, Customer Success Manager or Client Service Team Lead positions.
- **Gaps:** The profile doesn’t state team size, industry, CRM platforms, other languages or measurable results.
- **Screening question 1:** “How many people did you manage, and how did you coach underperformers?”
- **Screening question 2:** “Tell me about a difficult customer escalation you resolved and what the outcome was.”
- **Screening question 3:** “Which CRM tools have you used, and how did you use their data to improve service?”
- **Screening question 4:** “Which metric, such as CSAT, response time or retention, did you improve, and by how much?”
- **Recommendation:** Invite her to a phone screen if the role is in customer support or customer success, and share the job description for a proper fit assessment.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie’s three years managing customer support, plus her conflict resolution, CRM and fluent English skills and relevant Business Administration degree, make her a strong candidate for a customer-facing role, though final fit should be confirmed against the specific job requirements, which weren’t provided.

**My recommendation to the hiring committee:**
I recommend Format A (labeled fields) because its fixed keys (`PROFILE`, `STRENGTHS`, `WATCH OUT`) produce identical, predictable sections that both ATS software and recruiters can parse reliably across dozens of CVs. By contrast, Format B expanded into nine unrequested bullets including screening questions, while Format C compressed too much context into a single sentence.

## Chosen Format

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose this format because fixed, explicitly named fields guarantee consistent, machine-parseable output for ATS software while giving the hiring committee a balanced summary without extra noise.
```
---

## First Card Prompts

**System prompt used in profile.py:**
> You are an HR recruiter at a tech company using ATS software.
> Summarize every candidate using ONLY these exact labeled fields:
>
> CANDIDATE: [Full Name — Current or Last Role]
> SKILLS:
> - [Skill 1]
> - [Skill 2]
> - [Skill 3]
> VERDICT: [One-sentence recruiter verdict on the candidate's fit]
>
> Strict rules:
> - Use plain text only. Never use Markdown formatting (no **, *, or #).
> - List a maximum of 3 concise skill bullet points using a hyphen (-).
> - Keep the verdict to exactly one sentence.
> - Never add greetings, introductions, extra fields, or closing commentary.

**User prompt template used in profile.py:**
> Here is the candidate profile to summarize:
>
> {candidate_profile}
>
> Write a structured candidate card following the exact format defined in your instructions.

**What would happen without the system prompt:**
Without the system prompt, the model would improvise a different layout on every run—such as Markdown tables, bold headings, or extra sections like career objectives and screening questions. That inconsistency would break the clean card rendering in `index.html` and make the output unreliable for both ATS parsing and recruiter review.