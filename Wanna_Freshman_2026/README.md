# UIT Wanna Freshman 2026 — Writeups

Tổng hợp writeup các bài mình đã giải trong giải đấu **UIT Wanna Freshman 2026**.

## Event Overview

| Field | Details |
| :--- | :--- |
| **Event** | UIT Wanna Freshman 2026 |
| **Date Solved** | 2026-12-14 |
| **Focus** | Web Exploitation |
| **Challenges Solved** | 4 |

---

## Solved Challenges

| Challenge | Category | Author | Stack | Key Technique | Date | Writeup |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SQLi Bypass WAF** | `Web` | `Winky` | Flask + SQLite | `UNION` SQLi, bypass whitespace filter bằng `/**/` | 2026-12-14 | [Read Writeup](./SQLi_Bypass_WAF/Solve/writeup.md) |
| **TIU** | `Web` | `Winky` | Flask + Redis | SSRF bypass localhost blacklist (`0`), Redis RESP qua `gopher://`, double URL-encode + `HGETALL` | 2026-12-14 | [Read Writeup](./TIU/Solve/writeup.md) |
| **Slopped Wishing Well Revenged** | `Web` | `Ahrial` | PHP | PHP Object injection | 2026-12-14 |[Read Writeup](./Slopped_Wishing_Well_Revenged/Solve/writeup.md) |
| **Yuuka's suspicion** | `Web` | `yuwkaa` | Blackbox | LFI + Path Traversel | 2026-12-14 | [Read Writeup](./Yuuka_suspicion/writeup.md) |

