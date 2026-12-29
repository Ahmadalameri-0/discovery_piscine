"""
outreach.py
-----------
Exercise 03 — Three Clients, No Excuses (Agentic 3x0 - Feed the Machine)

Processes all 3 client profiles from clients.txt in two versions:
  1. Original outreach emails (strict grounding, no invention)
  2. Updated outreach emails (adds natural handling for potentially outdated CRM data)

Makes 6 API calls total (3 clients × 2 versions) and renders both sections
in index.html.

Usage:
    python3 outreach.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.4
MAX_TOKENS  = 2048

SCRIPT_DIR                 = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE           = os.path.join(SCRIPT_DIR, "index.html")
HTML_ORIGINAL_PLACEHOLDER  = "<!-- ORIGINAL_EMAILS -->"
HTML_UPDATED_PLACEHOLDER   = "<!-- UPDATED_EMAILS -->"
CLIENTS_FILE               = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails — Original &amp; Updated</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">

        <h2 class="section-title">Version 1 — Original Outreach Emails</h2>
        <div class="emails-list">
            <!-- ORIGINAL_EMAILS -->
        </div>

        <h2 class="section-title">Version 2 — Updated Emails (Handling Data Uncertainty)</h2>
        <div class="emails-list">
            <!-- UPDATED_EMAILS -->
        </div>

    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print("  Add: GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send a system prompt and a user prompt to the AI via Groq."""
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")
        if status == 401:
            print("  [ERROR] Authentication failed (HTTP 401).")
        elif status == 429:
            print("  [ERROR] Too many requests too quickly (HTTP 429). Wait 60 seconds.")
        else:
            print(f"  [ERROR] Unexpected API response (HTTP {status}): {body}")
        sys.exit(1)
    except OSError:
        print("  [ERROR] Could not connect to api.groq.com.")
        sys.exit(1)

    print("  Response received.\n")
    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """Read client profiles from clients.txt separated by '---'."""
    if not os.path.exists(filepath):
        print(f"  [ERROR] '{filepath}' not found.")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def format_emails(emails: list, label_prefix: str = "Client") -> str:
    """Format a list of email strings into HTML <div class='email-card'> blocks."""
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">{label_prefix} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_emails)


def generate_html(original_emails: list, updated_emails: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """Generate index.html with both original and updated email versions."""
    html = HTML_TEMPLATE
    html = html.replace(HTML_ORIGINAL_PLACEHOLDER, format_emails(original_emails, "Original — Client"))
    html = html.replace(HTML_UPDATED_PLACEHOLDER,  format_emails(updated_emails,  "Updated — Client"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(original_emails)} original + {len(updated_emails)} updated emails written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to compare both versions.\n")


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

SYSTEM_PROMPT_ORIGINAL = """
You are a sales representative at a software company writing short, personalized outreach emails based strictly on CRM prospect profiles.

Strict rules:
- Use ONLY the facts explicitly stated in the provided profile. Never invent, guess, or assume company details, product features, metrics, or contact names.
- Address the contact by their exact name from the profile (if available).
- Reference at least 2 specific details from the profile naturally, tailored specifically to that prospect's industry and situation so no two emails feel like the same template.
- Keep the entire email between 5 and 8 non-empty lines total (including the Subject line, greeting, body, CTA, and sign-off).
- End the body with one clear, low-friction call to action.
- Sign off simply as "Sales Representative" (never use placeholders like [Your Name] or [Company Name]).
- Missing or unknown data: if fields are missing or marked "unknown", never fabricate details—acknowledge naturally that their profile details were incomplete and invite them to share their current needs.
- Plain text only. Never use Markdown formatting (no **, *, or #) and never add commentary outside the email.
"""

OUTDATED_DATA_RULE = """
Data currency rule:
- CRM records can sometimes be outdated—a prospect's role, tools, or priorities may have shifted since the notes were logged.
- Weave a brief, natural check-in into the email that leaves room for their situation to have changed (for example, checking whether they still oversee that area or if that challenge is still a priority), without sounding apologetic, robotic, or like a legal disclaimer.
"""

SYSTEM_PROMPT_UNCERTAINTY = SYSTEM_PROMPT_ORIGINAL.strip() + "\n\n" + OUTDATED_DATA_RULE.strip()

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client following all rules in your instructions.
Reference at least 2 specific details from the profile (when available) without inventing any information.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")
    print(f"  Generating Original and Updated versions ({len(clients) * 2} API calls total)...\n")

    original_emails = []
    for i, profile in enumerate(clients, start=1):
        print(f"  [Original] Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        original_emails.append(call_ai(SYSTEM_PROMPT_ORIGINAL, user_prompt))

    updated_emails = []
    for i, profile in enumerate(clients, start=1):
        print(f"  [Updated]  Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        updated_emails.append(call_ai(SYSTEM_PROMPT_UNCERTAINTY, user_prompt))

    generate_html(original_emails, updated_emails)
