---
tags: [prove-it]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I fixed the bug where our admin dashboard showed the wrong trial-to-paid conversion rate. I rewrote metrics/conversion.py, added 18 unit tests (all green) and the PR is merged. Can I close the ticket? The code is in this folder.

Input files: app/admin.py, metrics/conversion.py, tests/test_conversion.py
