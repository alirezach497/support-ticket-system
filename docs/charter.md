# Project Charter — Group E

**Instructor:** Morteza Sabzi — **Term:** Fall 1405

- **Project:** Support Ticket Tracking System
- **Problem:** Requests arrive by email and messenger, and some are never answered.
- **Main users:** requester, support agent, support supervisor
- **Expected value:** every ticket has an owner, a status and a history.
- **Three core features:** create a ticket, assign it, manage its status
- **Out of scope:** phone and SMS; network and equipment monitoring; payroll and agent evaluation; knowledge base and user training
- **Constraints and risks:** Python 3 and SQLite, no internet dependency. Main risk: correctness of the state transitions.

## Members and responsibilities (rotating every three sessions)
| Member | Name | Sessions 1–3 | 4–6 | 7–9 | 10–12 |
|---|---|---|---|---|---|
| 1 (leader) | Alireza Cheraghalei | Configuration | Requirements | Analysis | Implementation |
| 2 | Mohammad Matin Khodaveisi | Requirements | Analysis | Implementation | Configuration |
| 3 | Amirhossein Dehghani | Analysis | Implementation | Configuration | Requirements |
| 4 | Mohammad Mahdi Abbasi | Implementation | Configuration | Requirements | Analysis |

## Working rules
Each member works on a separate branch; merge into `main` after review; write meaningful commit messages.
