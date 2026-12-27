# Exercise 01 — Format as a Constraint

## Format Tests

### Format A — Labeled Fields (ATS-friendly)

**System prompt:**
> You are an HR recruiter. Always respond using these exact fields:
> PROFILE: [one sentence]
> STRENGTHS: [one sentence]
> WATCH OUT: [one gap or missing information]
> Never add anything outside these three fields.

**Result:**
> PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor’s degree in Business Administration.
>
> STRENGTHS: She combines conflict resolution, CRM tool knowledge and fluent English with management experience, a strong mix for leading customer-facing work.
>
> WATCH OUT: Her application gives no measurable results or team size (such as customer satisfaction scores, resolution times or number of direct reports), so the scope and impact of her management can’t be judged.

---

### Format B — Bullet List

**System prompt:**
> You are an HR recruiter. Always respond with a bullet list only.
> No introduction, no conclusion.
> Each bullet is one sentence maximum.

**Result:**
- **Profile:** Sophie Bernard brings 3 years of customer support management experience and a Bachelor’s degree in Business Administration.
- **Strengths:** Her conflict resolution, CRM and fluent English skills suit a customer-facing leadership role.
- **Best-fit roles:** Consider her for Customer Support Manager, Customer Success Manager or Client Service Team Lead positions.
- **Gaps:** The profile doesn’t state team size, industry, CRM platforms, other languages or measurable results.
- **Screening question 1:** “How many people did you manage, and how did you coach underperformers?”
- **Screening question 2:** “Tell me about a difficult customer escalation you resolved and what the outcome was.”
- **Screening question 3:** “Which CRM tools have you used, and how did you use their data to improve service?”
- **Screening question 4:** “Which metric, such as CSAT, response time or retention, did you improve, and by how much?”
- **Recommendation:** Invite her to a phone screen if the role is in customer support or customer success, and share the job description for a proper fit assessment.

---

### Format C — One-Line Verdict

**System prompt:**
> You are an HR recruiter. Respond with exactly one sentence.
> Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**
> SHORTLIST: Sophie’s three years managing customer support, plus her conflict resolution, CRM and fluent English skills and relevant Business Administration degree, make her a strong candidate for a customer-facing role, though final fit should be confirmed against the specific job requirements, which weren’t provided.

---

### Recommendation

I recommend Format A (labeled fields) because its fixed field names (`PROFILE`, `STRENGTHS`, `WATCH OUT`) keep every candidate summary structurally identical and easy for ATS software to parse programmatically. Format B drifted into nine bullets with unrequested screening questions, and Format C sacrificed useful detail by forcing everything into one sentence.

---

## Prompt Template (`USER_PROMPT_TEMPLATE`)

Unlike the static `USER_PROMPT` in `article.py` (which hardcoded a single event), `USER_PROMPT_TEMPLATE` uses a `{candidate_profile}` placeholder that Python fills dynamically at runtime with each candidate's data from `candidates.txt`. This separation lets one reusable prompt process dozens of different profiles automatically while keeping every card structurally identical.