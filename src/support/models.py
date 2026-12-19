"""Entities and domain rules of the support ticket tracking system."""
from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(str, Enum):
    OPEN = "Open"
    IN_PROGRESS = "In progress"
    ANSWERED = "Answered"
    CLOSED = "Closed"


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


# The only allowed transitions. CLOSED -> OPEN happens only through the reopen event.
TRANSITIONS = {
    Status.OPEN: {Status.IN_PROGRESS},
    Status.IN_PROGRESS: {Status.ANSWERED},
    Status.ANSWERED: {Status.CLOSED},
    Status.CLOSED: set(),
}


class DomainError(Exception):
    """A business rule was violated."""


@dataclass
class Ticket:
    id: int
    title: str
    description: str
    category: str
    priority: Priority
    status: Status
    created_at: str
    assignee: str | None = None
    note_count: int = 0

    def ensure_editable(self):
        if self.status is Status.CLOSED:
            raise DomainError("A closed ticket cannot be edited; reopen it first")

    def change_status(self, new: Status):
        if new not in TRANSITIONS[self.status]:
            raise DomainError(f"Illegal transition: {self.status.value} -> {new.value}")
        if new is Status.IN_PROGRESS and not self.assignee:
            raise DomainError("An unassigned ticket cannot be started")
        if new is Status.ANSWERED and self.note_count == 0:
            raise DomainError("A reply note is required before a ticket can be Answered")
        self.status = new

    def reopen(self):
        if self.status is not Status.CLOSED:
            raise DomainError("Only a closed ticket can be reopened")
        self.status = Status.OPEN
