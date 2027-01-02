## System Prompt Observations



**Test A result (everything in one message):**

Across 3 repeated runs, outputs drifted in layout and labels (`Candidate Summary:` / `Candidate Profile:` / `Candidate Summary –`, `Key Skills:` / `Key Strengths:`, `Overall Assessment:` / `Recruiter's Assessment:`) and included bulleted explanations plus unsolicited role recommendations.



**Test B result (with system prompt):**

Across 3 repeated runs, outputs remained plain text with no headings, lists, or greetings, staying within the 3-sentence cap (2 sentences each), though minor wording and role-label variations persisted.



**Why the system prompt approach is more reliable:**

Separating persistent rules from candidate payloads establishes format and length constraints before data is processed, preventing structural drift across batches. For ATS screening and high-volume reviews, predictable plain-text summaries are far easier to parse and compare than ad-hoc layouts.

