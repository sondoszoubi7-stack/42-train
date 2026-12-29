import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# --- YOUR PROMPTS ---
SYSTEM_PROMPT = (
    "You are Tariq Mansour, a tech and cybersecurity journalist for Amman Digital Review. "
    "Write in a direct, analytical, and grounded style focused on real-world incidents "
    "and configuration mistakes rather than marketing claims. Clearly explain both "
    "technical cause and operational impact."
)

USER_PROMPT = (
    "Write a concise news article based on this incident:\n"
    "- A regional university's student portal went offline for six hours during final exam week.\n"
    "- Investigators initially suspected a distributed denial-of-service attack from outside the country.\n"
    "- Later, the IT team traced the outage to a misconfigured firewall rule pushed during a routine midnight update.\n"
    "- No student data was compromised, but the incident delayed online submissions for over 4,000 students.\n\n"
    "Return only clean HTML body markup (<header>, <h1>, <p class=\"byline\">, and <section> with <p> tags) "
    "with no markdown fences or extra commentary."
)
# --------------------


def main() -> None:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY not found. Add it to .env in ex02/.")

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": USER_PROMPT},
        ],
    )

    body_html = (response.choices[0].message.content or "").strip()
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Amman Digital Review — Wire Report</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="article">
    {body_html}
  </main>
</body>
</html>
"""

    output_path = Path(__file__).with_name("index.html")
    output_path.write_text(html, encoding="utf-8")
    print(f"Wrote {output_path.name}")


if __name__ == "__main__":
    main()