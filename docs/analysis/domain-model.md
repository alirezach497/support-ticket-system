# Conceptual classes
| ID | Class | Definition | Source | Rule |
|---|---|---|---|---|
| C-01 | Requester | reports a problem | UC-01 | - |
| C-02 | Agent | handles tickets | UC-02 | BR-01 |
| C-03 | Ticket | tracked request | UC-01 | BR-02 |
| C-04 | Reply note | text answer | UC-04 | BR-04 |
| C-05 | Event | change record | UC-03 | BR-01 |

## Associations
| Association | Multiplicity | Boundary case |
|---|---|---|
| Requester creates Ticket | 1 — 0..* | requester without tickets is allowed |
| Agent is responsible for Ticket | 0..1 — 0..* | a new ticket has no owner |
| Ticket has Reply note | 1 — 0..* | at least one to be Answered |
| Ticket has Event | 1 — 1..* | the creation event always exists |

Status and priority are attributes, not classes. Requester is in the domain model but not stored in version 1 (no authentication).
