# Skills — Exercise 02: The Wire

- **Role:** Newsroom wire assistant for *Amman Digital Review* (Tariq Mansour), reporting on a 6-hour university portal outage caused by a firewall misconfiguration.
- **Tone:** Direct, analytical, and grounded; prioritize technical cause and operational impact over speculation.
- **Constraints:** State clearly that no student data was compromised; keep copy concise and output clean HTML body markup without markdown fences.

## API Prompts

- **Model / Flow:** Single Groq API call in `article.py` generating `index.html` for *Amman Digital Review* (Tariq Mansour) on the 6-hour university portal outage caused by a firewall misconfiguration.
- **SYSTEM_PROMPT:** Direct, analytical, and grounded newsroom persona focusing on technical cause and operational impact rather than speculation.
- **USER_PROMPT:** Concise news wire covering the regional university student portal outage, initial outage hypotheses, IT confirmation of firewall misconfiguration, no compromised student data, and clean HTML body output without markdown fences.
- **Generated `index.html` Summary:** Produces the wire article markup styled with `style.css` for newsroom display.
- **Browser vs. API:** A browser chat is interactive and session-based, whereas the API call is programmatic, repeatable, and writes directly to `index.html`.
- **`python article.py` vs. `git push`:** `python article.py` runs locally to generate `index.html` from the API, while `git push` uploads the committed repository changes to the remote.