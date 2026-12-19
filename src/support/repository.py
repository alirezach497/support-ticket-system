"""Data access layer (SQLite)."""
import sqlite3

from .models import Priority, Status, Ticket

SCHEMA = """
CREATE TABLE IF NOT EXISTS agent (
    username TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS ticket (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    category TEXT NOT NULL,
    priority INTEGER NOT NULL CHECK (priority IN (1, 2, 3)),
    status TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','ANSWERED','CLOSED')),
    created_at TEXT NOT NULL,
    assignee TEXT REFERENCES agent(username)
);
CREATE TABLE IF NOT EXISTS reply_note (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL REFERENCES ticket(id),
    author TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ticket_event (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL REFERENCES ticket(id),
    kind TEXT NOT NULL,
    detail TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


class Repository:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.executescript(SCHEMA)

    def add_agent(self, username):
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO agent VALUES (?)", (username,))

    def agent_exists(self, username):
        return self.db.execute(
            "SELECT 1 FROM agent WHERE username=?", (username,)).fetchone() is not None

    def insert_ticket(self, title, description, category, priority, created_at):
        with self.db:
            cur = self.db.execute(
                "INSERT INTO ticket(title,description,category,priority,status,created_at)"
                " VALUES (?,?,?,?,?,?)",
                (title, description, category, int(priority), Status.OPEN.name, created_at))
        return cur.lastrowid

    def _to_ticket(self, row):
        return Ticket(row[0], row[1], row[2], row[3], Priority(row[4]),
                      Status[row[5]], row[6], row[7], row[8])

    def _select(self, where="", args=()):
        sql = ("SELECT t.*, (SELECT COUNT(*) FROM reply_note n WHERE n.ticket_id=t.id)"
               " FROM ticket t " + where)
        return [self._to_ticket(r) for r in self.db.execute(sql, args)]

    def get(self, ticket_id):
        found = self._select("WHERE t.id=?", (ticket_id,))
        return found[0] if found else None

    def agent_tickets(self, agent, statuses):
        marks = ",".join("?" * len(statuses))
        return self._select(
            f"WHERE t.assignee=? AND t.status IN ({marks})"
            " ORDER BY t.priority DESC, t.created_at, t.id",
            (agent, *[s.name for s in statuses]))

    def save(self, t):
        with self.db:
            self.db.execute(
                "UPDATE ticket SET title=?,description=?,priority=?,status=?,assignee=?"
                " WHERE id=?",
                (t.title, t.description, int(t.priority), t.status.name, t.assignee, t.id))

    def add_note(self, ticket_id, author, body, at):
        with self.db:
            self.db.execute(
                "INSERT INTO reply_note(ticket_id,author,body,created_at) VALUES (?,?,?,?)",
                (ticket_id, author, body, at))

    def add_event(self, ticket_id, kind, detail, at):
        with self.db:
            self.db.execute(
                "INSERT INTO ticket_event(ticket_id,kind,detail,created_at) VALUES (?,?,?,?)",
                (ticket_id, kind, detail, at))

    def events(self, ticket_id):
        return self.db.execute(
            "SELECT kind, detail FROM ticket_event WHERE ticket_id=? ORDER BY id",
            (ticket_id,)).fetchall()

    def count_by_status(self, start, end):
        return dict(self.db.execute(
            "SELECT status, COUNT(*) FROM ticket"
            " WHERE date(created_at) BETWEEN ? AND ? GROUP BY status", (start, end)))
