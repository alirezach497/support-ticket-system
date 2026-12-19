# Design
## Design class diagram
![](images/class.png)
## System sequence diagram
![](images/sequence-system.png)
## Sequence diagram: handling a ticket (with rejection path)
![](images/sequence-handling.png)
## Packages and dependencies
![](images/packages.png)

## Operation contract `change_status(id, ANSWERED)`
- Precondition: the ticket exists, is In progress and has at least one note
- Success: status is Answered and an event is stored
- Rejection: `DomainError`, nothing changes

## Design decisions (GRASP)
**D-01 Where the transition rule lives.** Options: CLI or `Ticket`. Chosen: `Ticket` (Information Expert), because it holds status, owner and note count. Cost: the object must be loaded before a change.

**D-02 Coordination.** Options: CLI talks to the database, or a `TicketService` controller. Chosen: controller, so a UI change does not change the rules. Cost: one more layer.

## Data model
![](images/er.png)

| Field | Domain | Rule |
|---|---|---|
| ticket.priority | 1 to 3, required | CHECK |
| ticket.status | OPEN, IN_PROGRESS, ANSWERED, CLOSED | CHECK |
| ticket.assignee | existing agent or null | foreign key |
| reply_note.ticket_id | required | foreign key |

The schema is in `src/support/repository.py`. Transitions and BR-04 are enforced in the domain layer.

## Traceability
| Requirement | Use case | Code | Test |
|---|---|---|---|
| FR-01 | UC-01 | create | T-01..03 |
| FR-02 | UC-02 | assign | T-06, T-07 |
| FR-03 | UC-03 | change_status | T-04, T-05, T-10 |
| FR-04 | UC-04 | add_note | T-04, T-08 |
| FR-05 | UC-05 | open_list, queue | T-11, T-12 |
| FR-06 | UC-06 | report | T-14, T-15 |
| FR-07 | UC-07 | reopen | T-09 |
| FR-08 | UC-02, 03 | ticket_event | T-06 |
| FR-09 | UC-05 | closed_list | T-13 |

## Repository layout
`src/support/` code, `tests/` tests, `docs/` documentation.
