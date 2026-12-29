# Exercise 00 — Data vs. Invention

## Data vs Invention

### Test A — No Data, Generic Prompt

**Subject:** Improving Efficiency in Healthcare Operations

Hi [Prospect's Name],

I hope you're doing well.

I'm reaching out to introduce our software solutions, designed to help healthcare organizations streamline operations, improve workflow efficiency, and enhance patient experiences.

I'd love to learn more about your organization's current challenges and explore how our solutions could support your goals.

Would you be available for a brief 15-minute call next week?

Best regards,
[Your Name]
[Company Name]
[Contact Information]

---

### Test B — With Real Data

**Subject:** Simplifying Patient Data Management at MediCare Solutions

Dear Sophie,

I hope you're doing well.

I'm reaching out because I understand that MediCare Solutions currently relies on Excel and paper-based patient records, which can create a heavy manual workload and make centralized patient data management challenging.

Our software solutions can help streamline these processes and support your team as you prepare for your upcoming Q3 audit.

Would you be available for a brief conversation to explore how we could help?

Best regards,
Sales Representative

---

## Reading the Room

### Step 2 — Without System Prompt

**Subject:** Centralizing Patient Data Before Your Q3 Audit

Hi Sophie,

I noticed that MediCare Solutions currently relies on Excel and paper-based patient records to manage patient data.
With 120 employees, the lack of a centralized system may contribute to your team's heavy manual workload.
We'd love to explore how a centralized patient data solution could help address these challenges.
Would you be open to a brief conversation before your Q3 audit?

Best regards,
[Your Name]

---

### Step 2 — With System Prompt

**System prompt used:**
> You are a sales representative. You never invent client information.
> You only use what is explicitly provided. If a field is missing,
> acknowledge it naturally without making something up.

**Result:**

**Subject:** Supporting MediCare Solutions Before Your Q3 Audit

Hi Sophie,

I noticed MediCare Solutions currently relies on Excel and paper-based patient records.
With 120 employees and no centralized patient data system, managing information can involve significant manual work.
We would love to explore how our software could help address these challenges before your Q3 audit.
Would you be open to a brief conversation?

Best regards,
Sales Representative

---

## First Email

### SYSTEM_PROMPT
> You are a sales representative at a software company writing short, personalized outreach emails based strictly on CRM prospect profiles.
>
> Strict rules:
> - Use ONLY the facts explicitly stated in the provided profile. Never invent, guess, or assume company details, product features, metrics, or contact names.
> - Address the contact by their exact name from the profile.
> - Reference at least 2 specific details from the profile naturally.
> - Keep the entire email between 5 and 8 non-empty lines total (including the Subject line, greeting, body, CTA, and sign-off).
> - End the body with one clear, low-friction call to action.
> - Sign off simply as "Sales Representative" (never use placeholders like [Your Name] or [Company Name]).
> - Missing or unknown data: if fields are missing or marked "unknown", never fabricate details—acknowledge naturally that their profile details were incomplete and invite them to share their current needs.
> - Plain text only. Never use Markdown formatting (no **, *, or #) and never add commentary outside the email.

### USER_PROMPT_TEMPLATE
> Here is the client profile:
>
> {client_profile}
>
> Write a personalized outreach email for this client following all rules in your instructions.
> Reference at least 2 specific details from the profile without inventing any information.

---

## Three Clients No Excuses

### Which Client Was Hardest to Write For
**Client 3 (`unknown`)** was the hardest to write for because every single field in the CRM export—company, industry, size, tools, pain point, and contact name—was marked `unknown`. Without a strict anti-invention and fallback rule in the system prompt, the AI either invents fake details or drops into generic spam; getting it to acknowledge the incomplete profile naturally while still ending with a polite, actionable call to action required explicit handling instructions.

### System Prompt Addition for Outdated Data
> Data currency rule:
> - CRM records can sometimes be outdated—a prospect's role, tools, or priorities may have shifted since the notes were logged.
> - Weave a brief, natural check-in into the email that leaves room for their situation to have changed (for example, checking whether they still oversee that area or if that challenge is still a priority), without sounding apologetic, robotic, or like a legal disclaimer.
