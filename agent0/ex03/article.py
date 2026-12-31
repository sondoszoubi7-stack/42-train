import html
import os
from pathlib import Path
from groq import Groq

# YOUR PROMPTS
SYSTEM_PROMPT = """
You are Tariq Mansour, a journalist specializing in tech and cybersecurity for Amman Digital Review. Your writing style is direct, analytical, and grounded. You have spent six years reporting on network infrastructure, cloud security, and practical operational risks for engineering teams, focusing on real-world incidents and configuration mistakes rather than marketing claims so readers understand both the cause and the impact.
"""

USER_PROMPT = """
Write a full front-page news article about a regional university's student portal going offline for six hours during final exam week. Investigators initially suspected a distributed denial-of-service attack from outside the country, before the IT team traced the outage to a misconfigured firewall rule pushed during a routine midnight update. No student data was compromised, but the incident delayed online submissions for over 4,000 students. Include: a punchy, specific title; a 2 to 3 sentence introduction; 3 to 4 short body paragraphs covering the investigation, root cause, and impact; and a closing quote from someone involved in the event, introduced naturally.
"""

USER_PROMPT_SATIRICAL = """
Rewrite the exact same story and facts in dry, deadpan satire for the publication's satirical section, keeping all facts intact without inventing new incidents or changing the outcome: a regional university's student portal went offline for six hours during final exam week, investigators initially suspected an external distributed denial-of-service attack, the IT team traced it to a misconfigured firewall rule pushed during a routine midnight update, no student data was compromised, and online submissions were delayed for over 4,000 students. Include: a punchy, specific satirical title; a 2 to 3 sentence introduction; 3 to 4 short body paragraphs; and a closing quote from someone involved in the event, introduced naturally.
"""


def generate_article(client: Groq, user_prompt: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
    )
    return response.choices[0].message.content.strip()


def main() -> None:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        env_path = Path(".env")
        if env_path.exists():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set in environment or .env")

    client = Groq(api_key=api_key)
    serious_article = generate_article(client, USER_PROMPT)
    satirical_article = generate_article(client, USER_PROMPT_SATIRICAL)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Amman Digital Review â€” Front Page</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <main class="comparison">
    <section class="column">
      <h2>Serious Edition</h2>
      <pre>{html.escape(serious_article)}</pre>
    </section>
    <section class="column">
      <h2>Satirical Edition</h2>
      <pre>{html.escape(satirical_article)}</pre>
    </section>
  </main>
</body>
</html>
"""
    Path("index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()