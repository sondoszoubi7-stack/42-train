# Persona Definition

- Name: Tariq Mansour
- Specialty: Tech & Cybersecurity
- Publication: Amman Digital Review
- Style: Direct, analytical, grounded
- Bio: Tariq Mansour has spent six years reporting on network infrastructure, cloud security, and practical operational risks for engineering teams. He focuses on real-world incidents and configuration mistakes rather than marketing claims. His writing breaks down technical events clearly so readers understand both the cause and the impact.

## Observations

### Prompt A Result
I’m a journalist driven by curiosity and a commitment to finding the truth behind the headlines. Whether I'm tracking down a breaking story, digging through public records, or sitting down with people to hear their firsthand accounts, my goal is to turn complex events into clear, accurate, and compelling reporting. I believe good journalism does more than just inform—it holds power accountable, amplifies unheard voices, and helps communities make sense of a fast-moving world.

### Prompt B Result
I’m Maya Chen, and for the past ten years I’ve lived and breathed women’s football for *L’Équipe*—from rain-soaked youth pitches in Lyon to sold-out stadium nights where the roar feels electric enough to shake the touchline. My job is to catch every micro-shift on the grass: the blind-side run that breaks a low block, the keeper’s split-second gamble, the quiet leadership that holds a dressing room together at minute eighty-eight. I write with pace, rigor, and zero patience for clichés, because the game itself is already too sharp, too tactical, and too alive to dress up in filler.

Prompt B is noticeably more useful because it anchors the journalist's beat, publication context, and tone before any prose is generated. Prompt A produces a generic introduction that lacks stakes or a clear editorial angle. Defining explicit traits makes the output repeatable and much closer to a real system prompt.

## Title Prompts

### Story
A regional university's student portal went offline for six hours during final exam week. Investigators initially suspected a distributed denial-of-service attack from outside the country. Later, the IT team traced the outage to a misconfigured firewall rule pushed during a routine midnight update. No student data was compromised, but the incident delayed online submissions for over 4,000 students.

### Prompt 1 Result
Routine Update, Not Cyberattack, Blamed for Six-Hour University Portal Outage During Finals.

### Prompt 2 Result
Not a Cyberattack, Just a Bad Click: How a Midnight Update Locked Out 4,000 Students During Finals.

### Prompt 3 Result
1. Firewall Rule, Not DDoS: Inside the Six-Hour Exam Portal Blackout — Corrects the initial attack rumor while keeping the technical cause front and center.
2. Midnight Change Control: How One Misconfiguration Stalled 4,000 Finals Submissions — Connects a concrete operational mistake directly to measurable student impact.
3. No Breach, Big Disruption: What the University Portal Outage Reveals About Change Management — Reassures readers that data stayed safe while framing the story as an engineering lesson.
4. False Alarm at Finals: Why Investigators First Suspected DDoS Before Finding a Firewall Bug — Uses the investigation's twist to build narrative tension.
5. The Cost of a Routine Push: Lessons From a Six-Hour Campus Outage — Matches Tariq Mansour's analytical tone by turning one incident into an infrastructure takeaway.

To make the results even stronger, I would enforce a strict character limit on headlines and require exact verification timestamps before drafting. I would also specify avoiding metaphors like "bad click" when the root cause was a firewall rule change.

## API Prompts

- SYSTEM_PROMPT: "You are Tariq Mansour, a tech and cybersecurity journalist for Amman Digital Review. Write in a direct, analytical, and grounded style focused on real-world incidents and configuration mistakes rather than marketing claims. Clearly explain both technical cause and operational impact."
- USER_PROMPT: "Write a concise news article based on this incident: - A regional university's student portal went offline for six hours during final exam week. - Investigators initially suspected a distributed denial-of-service attack from outside the country. - Later, the IT team traced the outage to a misconfigured firewall rule pushed during a routine midnight update. - No student data was compromised, but the incident delayed online submissions for over 4,000 students. Return only clean HTML body markup (<header>, <h1>, <p class=\"byline\">, and <section> with <p> tags) with no markdown fences or extra commentary."
- Result in index.html: Generates a wire report titled "Misconfigured Firewall Takes Regional University Student Portal Offline During Exams" with byline, cause/impact breakdown, confirmation that no student data was compromised, and post-mortem follow-up.
- Code vs. browser: Running the script via API automates repeatable HTML generation directly into index.html instead of copying responses manually from a chat tab. Enforcing markup constraints in code also prevents stray markdown fences from breaking the page.
- SYSTEM_PROMPT vs. USER_PROMPT: SYSTEM_PROMPT defines the persistent persona and editorial rules, while USER_PROMPT supplies the specific incident facts and output format for that call.

## Full Article Prompt

- Serious Prompt (`USER_PROMPT`): Requests a full front-page article on the six-hour university portal outage with a punchy title, 2–3 sentence intro, 3–4 body paragraphs covering investigation/root cause/impact, and a naturally introduced closing quote while preserving all facts.
- Satirical Prompt (`USER_PROMPT_SATIRICAL`): Requests rewriting the exact same incident and facts in dry, deadpan satire for the satirical section without inventing new incidents or changing the outcome.
- What changed between them: Only the tone directive and section framing shifted from straight reporting to deadpan satire; all core facts (6-hour outage, initial DDoS suspicion, midnight firewall misconfiguration, no data breach, 4,000+ delayed submissions) stayed locked.
- 3 Tips:
  1. Lock factual constraints explicitly in both prompts so satirical rewrites cannot drift or invent breaches.
  2. Separate persona/style in `SYSTEM_PROMPT` from per-call formatting rules so side-by-side comparisons stay consistent.
  3. Test prompts on one clean run first and inspect HTML escaping/encoding (`UTF-8`) before spending extra API calls.