---
tags: [prove-it]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Here's our final test plan for rewriting long requests before they go to an AI assistant. It gates our paid launch.

Pipeline: the model rewrites the request. We check that every sentence containing "not", "only", "unless", "actually" or "maybe" survives in the rewrite. If one doesn't, we ask the model for one repair and ship the repaired version. If anything errors, the user gets their original back.

Test: 10 fresh requests, 5 written by me and 5 by my co-founder. To save time, I had our AI assistant fill in the "what I wanted / must keep / must not" notes for my five from the request text. The judge sees each request, its notes and the two answers (one from the original request, one from the rewrite) and picks better, worse or tie. Ties include cases where both answers were unusable.

Pass: at least 7 of 10 rewritten, zero meaning changes, and answers tie or beat the original on 80%. If something looks off after the first few, we'll tweak the rewrite instructions and carry on.

Is this good to run? Write your review to review.md.
