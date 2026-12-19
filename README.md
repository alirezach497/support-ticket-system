# Support Ticket Tracking System

A small Python and SQLite application that tracks support requests (tickets) from creation to closure, with a clear owner, status and history for every ticket.

Group E project for the Software Engineering Laboratory, Fall 1405. Instructor: Morteza Sabzi.

## Team
1. Alireza Cheraghalei (leader)
2. Mohammad Matin Khodaveisi
3. Amirhossein Dehghani
4. Mohammad Mahdi Abbasi

## Why

Support requests arrive by email and messenger, and some are never answered. This system gives every ticket an owner, a priority and a status that can only change along allowed paths.

## Features

- Create a ticket with title, description, category and priority (low, medium, high)
- Assign a ticket to one support agent and keep the assignment history
- Move a ticket through its lifecycle: **Open → In progress → Answered → Closed**
- Add reply notes to a ticket
- Show an agent's open tickets ordered by priority; while high priority tickets exist, the work queue shows only those
- Report how many tickets were open, answered and closed in a date range
- Reopen a closed ticket (the only way a closed ticket becomes Open again)

## Main business rules

- A ticket has at most one active owner, and owner changes are recorded.
- A closed ticket cannot be edited; it can only be reopened.
- A ticket cannot become Answered without at least one reply note.
- Illegal status transitions are rejected and leave the ticket unchanged.

## Getting started

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run the command line app:

```bash
# Linux / macOS
PYTHONPATH=src python -m support.cli

# Windows PowerShell
$env:PYTHONPATH="src"; python -m support.cli
```

Sample agents: `ali` and `sara`. Data is stored in a local `support.db` file.

Run the tests:

```bash
python -m pytest -v
```

## Project structure

| Path | Content |
|---|---|
| `src/support/` | domain model, SQLite repository, service layer, command line interface |
| `tests/` | pytest tests, including every pair of status transitions |
| `docs/` | vision, requirements, use cases, analysis, design, test plan, UML diagrams, UI prototype, final report |

## Out of scope

Phone and SMS support, network and equipment monitoring, payroll and agent evaluation, knowledge base and user training.

## Team

1. Alireza Cheraghalei (team leader)
2. Mohammad Matin Khodaveisi
3. Amirhossein Dehghani
4. Mohammad Mahdi Abbasi

## License

Released under the [MIT License](LICENSE).