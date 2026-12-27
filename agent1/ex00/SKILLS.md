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