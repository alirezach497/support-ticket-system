"""Command line interface. Run: python -m support.cli (with PYTHONPATH=src)"""
from .models import DomainError, Status
from .repository import Repository
from .service import TicketService

MENU = """
1) New ticket    2) Assign        3) Change status
4) Add note      5) Agent queue   6) Report
7) Reopen        8) Open list     9) Closed list   0) Exit
"""


def show(tickets):
    if not tickets:
        print("Nothing to show.")
    for t in tickets:
        print(f"#{t.id} [{t.priority.name}] {t.status.value} - {t.title}")


def run(service, choice):
    if choice == "1":
        i = service.create(input("Title: "), input("Description: "), input("Category: "),
                           int(input("Priority (1-3): ")))
        print(f"Created: #{i}")
    elif choice == "2":
        service.assign(int(input("Ticket number: ")), input("Agent (ali/sara): "))
    elif choice == "3":
        i = int(input("Ticket number: "))
        options = [Status.IN_PROGRESS, Status.ANSWERED, Status.CLOSED]
        n = int(input("1) In progress 2) Answered 3) Closed: "))
        if n not in (1, 2, 3):
            raise ValueError
        service.change_status(i, options[n - 1])
    elif choice == "4":
        service.add_note(int(input("Ticket number: ")), input("Author: "), input("Text: "))
    elif choice == "5":
        show(service.queue(input("Agent: ")))
    elif choice == "6":
        print(service.report(input("From (YYYY-MM-DD): "), input("To: ")))
    elif choice == "7":
        service.reopen(int(input("Ticket number: ")))
    elif choice == "8":
        show(service.open_list(input("Agent: ")))
    elif choice == "9":
        show(service.closed_list(input("Agent: ")))
    else:
        print("Invalid option")


def main():
    repo = Repository("support.db")
    for agent in ("ali", "sara"):
        repo.add_agent(agent)
    service = TicketService(repo)
    while (choice := input(MENU + "> ").strip()) != "0":
        try:
            run(service, choice)
        except DomainError as e:
            print("Error:", e)
        except ValueError:
            print("Error: invalid numeric input")


if __name__ == "__main__":
    main()
