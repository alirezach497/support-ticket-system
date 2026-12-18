# Support Ticket Tracking System — Group E
Software Engineering Laboratory

**Instructor:** Morteza Sabzi — **Term:** Fall 1405

## Team
1. Alireza Cheraghalei (leader)
2. Mohammad Matin Khodaveisi
3. Amirhossein Dehghani
4. Mohammad Mahdi Abbasi

## Run (Python 3.10+)
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Linux/macOS: `PYTHONPATH=src python -m support.cli`
Windows PowerShell: `$env:PYTHONPATH="src"; python -m support.cli`

Tests: `python -m pytest -v` — sample agents: `ali`, `sara`

## Layout
`src/` code · `tests/` tests · `docs/` documents and diagrams

## Out of scope
Phone and SMS, network monitoring, payroll and evaluation, knowledge base.
