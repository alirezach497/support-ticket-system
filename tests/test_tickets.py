from datetime import datetime

import pytest

from support.models import DomainError, Priority, Status
from support.repository import Repository
from support.service import TicketService


def make():
    repo = Repository()
    repo.add_agent("ali")
    repo.add_agent("sara")
    return TicketService(repo, clock=lambda: datetime(2026, 10, 1, 9, 0))


def new(s, priority=2, title="Email outage"):
    return s.create(title, "Details", "Technical", priority)


def in_status(s, status):
    i = new(s)
    s.assign(i, "ali")
    if status is Status.OPEN:
        return i
    s.change_status(i, Status.IN_PROGRESS)
    if status is Status.IN_PROGRESS:
        return i
    s.add_note(i, "ali", "Reply")
    s.change_status(i, Status.ANSWERED)
    if status is Status.CLOSED:
        s.change_status(i, Status.CLOSED)
    return i


ALLOWED = {(Status.OPEN, Status.IN_PROGRESS), (Status.IN_PROGRESS, Status.ANSWERED),
           (Status.ANSWERED, Status.CLOSED)}


@pytest.mark.parametrize("source", list(Status))
@pytest.mark.parametrize("target", list(Status))
def test_every_transition(source, target):
    s = make()
    i = in_status(s, source)
    s_has_note = source in (Status.ANSWERED, Status.CLOSED)
    if (source, target) == (Status.IN_PROGRESS, Status.ANSWERED) and not s_has_note:
        s.add_note(i, "ali", "Reply")
    if (source, target) in ALLOWED:
        s.change_status(i, target)
        assert s.get(i).status is target
    else:
        with pytest.raises(DomainError):
            s.change_status(i, target)
        assert s.get(i).status is source


def test_create_valid():
    s = make()
    assert s.get(new(s)).status is Status.OPEN


def test_create_empty_title_rejected():
    with pytest.raises(DomainError):
        make().create("  ", "Details", "Technical", 2)


def test_create_invalid_priority_rejected():
    with pytest.raises(DomainError):
        new(make(), priority=4)


def test_answer_without_note_rejected():
    s = make()
    i = in_status(s, Status.IN_PROGRESS)
    with pytest.raises(DomainError):
        s.change_status(i, Status.ANSWERED)


def test_unassigned_cannot_start():
    s = make()
    with pytest.raises(DomainError):
        s.change_status(new(s), Status.IN_PROGRESS)


def test_reassign_is_recorded():
    s = make()
    i = new(s)
    s.assign(i, "ali")
    s.assign(i, "sara")
    assert s.get(i).assignee == "sara"
    assert ("assigned", "ali -> sara") in s.repo.events(i)
    assert s.open_list("ali") == []


def test_unknown_agent_rejected():
    s = make()
    with pytest.raises(DomainError):
        s.assign(new(s), "nobody")


def test_closed_is_read_only():
    s = make()
    i = in_status(s, Status.CLOSED)
    with pytest.raises(DomainError):
        s.add_note(i, "ali", "Late")
    with pytest.raises(DomainError):
        s.assign(i, "sara")


def test_reopen():
    s = make()
    i = in_status(s, Status.CLOSED)
    s.reopen(i)
    assert s.get(i).status is Status.OPEN


def test_reopen_non_closed_rejected():
    s = make()
    with pytest.raises(DomainError):
        s.reopen(new(s))


def test_queue_order_and_high_only():
    s = make()
    low, mid, high = new(s, Priority.LOW), new(s, Priority.MEDIUM), new(s, Priority.HIGH)
    for i in (low, mid, high):
        s.assign(i, "ali")
    assert [t.id for t in s.open_list("ali")] == [high, mid, low]
    assert [t.id for t in s.queue("ali")] == [high]


def test_queue_without_high_shows_all():
    s = make()
    low, mid = new(s, 1), new(s, 2)
    s.assign(low, "ali")
    s.assign(mid, "ali")
    assert [t.id for t in s.queue("ali")] == [mid, low]


def test_closed_list_does_not_overlap_open_list():
    s = make()
    closed = in_status(s, Status.CLOSED)
    opened = in_status(s, Status.OPEN)
    assert [t.id for t in s.closed_list("ali")] == [closed]
    assert [t.id for t in s.open_list("ali")] == [opened]


def test_report_counts_and_boundaries():
    s = make()
    for status in Status:
        in_status(s, status)
    assert s.report("2026-10-01", "2026-10-01") == {"open": 2, "answered": 1, "closed": 1}
    assert s.report("2026-10-02", "2026-10-03") == {"open": 0, "answered": 0, "closed": 0}


def test_report_reversed_range_rejected():
    with pytest.raises(DomainError):
        make().report("2026-10-02", "2026-10-01")
