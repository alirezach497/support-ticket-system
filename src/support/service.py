"""System use cases (GRASP controller)."""
from datetime import date, datetime

from .models import DomainError, Priority, Status


def _required(value, name):
    if not value or not value.strip():
        raise DomainError(f"{name} is required")
    return value.strip()


class TicketService:
    def __init__(self, repo, clock=datetime.now):
        self.repo = repo
        self.clock = clock

    def _now(self):
        return self.clock().isoformat(timespec="seconds")

    def get(self, ticket_id):
        ticket = self.repo.get(ticket_id)
        if ticket is None:
            raise DomainError("Ticket not found")
        return ticket

    def create(self, title, description, category, priority):
        title = _required(title, "Title")
        description = _required(description, "Description")
        category = _required(category, "Category")
        try:
            priority = Priority(priority)
        except ValueError:
            raise DomainError("Priority must be 1, 2 or 3") from None
        now = self._now()
        ticket_id = self.repo.insert_ticket(title, description, category, priority, now)
        self.repo.add_event(ticket_id, "created", "", now)
        return ticket_id

    def assign(self, ticket_id, agent):
        t = self.get(ticket_id)
        t.ensure_editable()
        if not self.repo.agent_exists(agent):
            raise DomainError("Unknown agent")
        if t.assignee == agent:
            raise DomainError("The ticket is already assigned to this agent")
        old, t.assignee = t.assignee, agent
        self.repo.save(t)
        self.repo.add_event(t.id, "assigned", f"{old or '-'} -> {agent}", self._now())

    def change_status(self, ticket_id, new_status):
        t = self.get(ticket_id)
        old = t.status
        t.change_status(new_status)
        self.repo.save(t)
        self.repo.add_event(t.id, "status", f"{old.name} -> {t.status.name}", self._now())

    def reopen(self, ticket_id):
        t = self.get(ticket_id)
        t.reopen()
        self.repo.save(t)
        self.repo.add_event(t.id, "reopened", "CLOSED -> OPEN", self._now())

    def add_note(self, ticket_id, author, body):
        t = self.get(ticket_id)
        t.ensure_editable()
        author = _required(author, "Author")
        body = _required(body, "Note text")
        self.repo.add_note(t.id, author, body, self._now())

    def queue(self, agent):
        """Work queue: while high priority tickets exist, only those are shown."""
        tickets = self.open_list(agent)
        high = [t for t in tickets if t.priority is Priority.HIGH]
        return high or tickets

    def open_list(self, agent):
        return self.repo.agent_tickets(agent, [Status.OPEN, Status.IN_PROGRESS])

    def closed_list(self, agent):
        return self.repo.agent_tickets(agent, [Status.CLOSED])

    def report(self, start: str, end: str):
        try:
            if date.fromisoformat(start) > date.fromisoformat(end):
                raise DomainError("Start date is after end date")
        except ValueError:
            raise DomainError("Date format must be YYYY-MM-DD") from None
        c = self.repo.count_by_status(start, end)
        return {
            "open": c.get("OPEN", 0) + c.get("IN_PROGRESS", 0),
            "answered": c.get("ANSWERED", 0),
            "closed": c.get("CLOSED", 0),
        }
