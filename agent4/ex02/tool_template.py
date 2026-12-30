"""
tool_template.py
----------------
Template for Agentic 4x0 - Make It Yours

Use this file as a reference when asking your AI to generate your tools.
You can paste this into a chat and say:
"Based on this template, write a Python script that does [describe your task]."

Do not submit this file. It is a starting point, not a tool itself.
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

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"
TEMPERATURE    = 0.5
MAX_TOKENS     = 600

HTML_OUTPUT_FILE = "dashboard/index.html"

# Match the markers in your dashboard card.
# For tool_01.py use "TOOL_01_OUTPUT", for tool_02.py use "TOOL_02_OUTPUT".
TOOL_SECTION = "TOOL_01_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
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
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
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

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(f"  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()
    if start_tag not in html:
        print()
        print(f"  [ERROR] Marker '{start_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else ""
        for line in content.split("\n")
    ).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        replacement,
        html,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
[Define who the AI is and what rules it follows for your specific task.]
"""

# ============================================================
# Get input from the user (adapt to your task)
# Example: user_input = input("Enter your content: ")
# For multi-line input, see the get_multiline_input example below.
# ============================================================

# def get_multiline_input(prompt: str) -> str:
#     print(f"  {prompt}")
#     print("  (Press Enter twice when done.)\n")
#     lines = []
#     prev_empty = False
#     while True:
#         try:
#             line = input()
#             if line == "" and prev_empty:
#                 break
#             prev_empty = (line == "")
#             lines.append(line)
#         except EOFError:
#             break
#     return "\n".join(lines).strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    # Replace this with your actual input collection:
    user_input = input("Enter your input: ").strip()

    user_prompt = f"""
[Describe what you want the AI to do with your input.]

Input:
{user_input}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    inject_into_dashboard(result)
