# Use Case Document
## Support Request Tracking System

| | |
|---|---|
| **Course** | Software Engineering Laboratory |
| **Group** | E |
| **Academic Term** | Fall 1405 |
| **Project** | Support Request Tracking System |
| **Document** | `docs/usecases.md` |
| **Author** | Amir Hossein Dehghani — Use Cases and Use Case Diagram |
| **Team Leader** | Alireza Cheraghali |
| **Other Members** | Mohammad Matin Khodaveusi; Mohammad Mahdi Abasi |
| **Version** | 1.2 — 4 December 2026 |
| **Status** | Draft for team review |

### Revision History

| Version | Date | Author | Change |
|---|---|---|---|
| 1.2 | 2026-12-04 | Amir Hossein Dehghani | Team leader's review: simplified the Other Members row in the header table to names only, without their assigned tasks |
| 1.1 | 2026-12-04 | Amir Hossein Dehghani | Checked against the team leader's project statement (§2.1–2.4, in Persian): all six required features and all business rules verified as covered; clarified BR-6 wording (see §7) and noted Python as the implementation language |
| 1.0 | 2026-12-04 | Amir Hossein Dehghani | First complete version: actors, use case list, diagram, detailed specifications of the main use cases, traceability to requirements |

---

## 1. Introduction

### 1.1 Purpose

This document describes what the Support Request Tracking System does from the users' point of view. It defines the actors, lists every use case, shows how actors and use cases are related in one Use Case Diagram, and specifies the main use cases in full detail — their normal flow, alternative flows, exceptions, preconditions, postconditions and acceptance criteria.

It is the bridge between `docs/vision.md` and `docs/requirements.md` on one side and `docs/analysis.md` and `docs/design.md` on the other:

- **Vision** says *why* the system exists: requests are scattered across e-mail and messaging apps and get forgotten.
- **Requirements** say *what* the system must do, as numbered requirements (FR-01 … FR-22, NFR-01 … NFR-10).
- **This document** says *who* does *what* with the system, and *in what order*.
- **Analysis and Design** will later say *how* the system does it internally (activity diagram, domain model, class and sequence diagrams).

### 1.2 Scope

In scope — everything in this document:

- Registration, e-mail verification, login and password reset.
- Submitting, viewing and following up a support request.
- Assigning a request to one agent, recording assignment changes, and a manager handling a request directly.
- Adding response notes and changing a request's status through the defined workflow: `Open → In Progress → Answered → Closed` (plus reopening a closed request).
- An agent's priority queue, with the special rule for high-urgency requests.
- Monitoring all requests and generating reports for a date range.

Out of scope — as in the Vision and Requirements documents:

- Telephone and SMS support, network/equipment monitoring, salary/performance evaluation, knowledge base and training, mandatory two-factor authentication (2FA), and an English interface in the first version. The interface is Persian (RTL).

### 1.3 References

| Document | Content used here |
|---|---|
| `docs/vision.md` | Goals, stakeholders, scope, vision statement |
| `docs/requirements.md` | FR-01 … FR-22, business rules, status workflow, acceptance criteria AC-01 … AC-10 |
| `README.md` | Project overview, roles, six core features, business rules 1–8, deliverables |
| Project statement from the team leader (§2.1–2.4) | Problem statement, the six required features, business rules and acceptance criteria, out of scope; implementation language: **Python** |

> **Check against the project statement (2026-12-04):** all six required features (§2.2) map to use cases in §3.2, and every business rule in §2.3 maps to a rule in §7. The implementation language is Python 3 (README § Technology, SQLite / pytest as suggested) — the use cases in this document are implementation-independent, so the choice of Python changes nothing in this document; it matters for `docs/design.md` and for the implementation phase.

### 1.4 Conventions

- **Use case IDs** are `UC-01` … `UC-20`.
- **Priority** uses MoSCoW, as in the Requirements document: Must / Should / Could.
- **Actor names** are written with a capital letter: Customer, Support Agent, Support Manager.
- A **request** is also called a **ticket** in the diagram and in the code. They mean the same thing.
- Statuses are written exactly as in the Requirements document: Open, In Progress, Answered, Closed.

---

## 2. Actors

The system has three human actors. There is one non-human (secondary) actor: the e-mail service.

| Actor | Description | Main goals |
|---|---|---|
| **Customer** | A person who needs help. Registers with an e-mail address and password, submits requests, tracks them and reads the answers. | Get a clear answer to a problem, know who is handling it and what its status is, and never have a request forgotten. |
| **Support Agent** | A staff member who handles assigned requests. Works only on the requests assigned to them. | See their own queue in priority order, answer clearly, and move each request through the workflow to closure. |
| **Support Manager** | A staff member who supervises the whole support process. A Manager is also an Agent: they can do everything an Agent can do, plus management tasks. | Make sure every request has exactly one responsible person, no request is left unanswered, and the quality of responses is monitored. |
| **E-mail Service** *(secondary actor)* | The external e-mail system used to send verification links, password-reset links and notifications. It is not a user of the system; the system calls it. | Deliver verification and reset links securely and reliably. |

### Actor generalisation

```
Support Manager ──▷ Support Agent
```

A Support Manager **inherits** all use cases of a Support Agent (view assigned queue, add a response note, update status). In addition, a Manager has their own use cases (assign requests, create/promote agents, monitor all requests, generate reports). This is shown in the diagram with a generalisation arrow from Manager to Agent, and it matches FR-20: a manager can assign a request to themselves and respond directly.

A Customer can never become an Agent by themselves (FR-12, BR in §7). Only a Manager can create an agent account (FR-10) or promote a Customer (FR-11).

---

## 3. Use Case Overview

### 3.1 Summary table

| ID | Use Case | Primary Actor | Priority | Requirements |
|---|---|---|---|---|
| UC-01 | Register Account | Customer | Must | FR-01, FR-02 |
| UC-02 | Verify E-mail Address | Customer | Must | FR-02, FR-03, FR-22 |
| UC-03 | Log In | Customer, Agent, Manager | Must | FR-04, NFR-02, NFR-03 |
| UC-04 | Reset Forgotten Password | Customer, Agent, Manager | Must | FR-05, NFR-04 |
| UC-05 | **Submit Support Request** | Customer | Must | FR-06, FR-07 |
| UC-06 | Attach File / Image to Request | Customer | Could | FR-07 |
| UC-07 | View My Requests and Their Statuses | Customer | Must | FR-08 |
| UC-08 | View Responses and Add Additional Information | Customer | Must | FR-09 |
| UC-09 | View Assigned Request Queue | Agent (Manager inherits) | Must | FR-16 |
| UC-10 | Add Response Note | Agent (Manager inherits) | Must | FR-17 |
| UC-11 | **Update Request Status** | Agent (Manager inherits) | Must | FR-18 |
| UC-12 | **Assign Request to Agent** | Manager | Must | FR-13, FR-14, FR-15, FR-20 |
| UC-13 | Change Assignment / Reassign Request | Manager | Must | FR-13, FR-14, FR-15 |
| UC-14 | Create Support Agent Account | Manager | Must | FR-10 |
| UC-15 | Promote Customer to Support Agent | Manager | Must | FR-11, FR-12 |
| UC-16 | Monitor All Requests | Manager | Must | FR-19 |
| UC-17 | Generate Request Report | Manager | Must | FR-21 |
| UC-18 | Handle Request Directly (Manager) | Manager | Must | FR-20 |
| UC-19 | Reopen Closed Request | Manager / Agent | Must | Business Rule 4 |
| UC-20 | Resend E-mail Verification Link | Customer | Should | FR-22 |

> **The two main use cases required by the project specification are UC-05 (Submit Support Request) and UC-11 (Update Request Status, together with UC-10 Add Response Note, because the two are inseparable: a request cannot move from In Progress to Answered without a response note). They are specified in full in §5.1 and §5.2. UC-12 (Assign Request to Agent) is also specified in full in §5.3 because assignment is the other core of the system — it is what guarantees that every request has exactly one responsible person.**

All other use cases are specified briefly in §5.4, with actor, trigger, pre/postconditions and the normal flow, so that no requirement is left without a use case (see the traceability matrix in §8).

### 3.2 The six core features — where they live

| Core feature (README § Required Features) | Use cases |
|---|---|
| 1. Request Registration | UC-05, UC-06 |
| 2. Support Agent Assignment | UC-12, UC-13, UC-18 |
| 3. Request Status Management | UC-11, UC-19 |
| 4. Response Notes | UC-10, UC-08 |
| 5. Agent Request Queue | UC-09 |
| 6. Request Reports | UC-17, UC-16 |

---

## 4. Use Case Diagram

The diagram is stored in two forms, so it can be reviewed and edited in either:

- **Image (for reading / presentation):** `diagrams/usecase-diagram.png`
- **Source (for editing):** `diagrams/usecase-diagram.puml` — PlantUML, renderable in Enterprise Architect, PlantUML, diagrams.net, or any PlantUML viewer. The `.puml` file is the authoritative source; the `.png` is its export.

![Use Case Diagram for the Support Request Tracking System](../diagrams/usecase-diagram.png)

### How to read the diagram

- **Actors** are the stick figures outside the system boundary: Customer on the left, Support Agent and Support Manager on the right.
- **The rectangle** is the system boundary: everything inside it is a function of the Support Request Tracking System.
- **Ellipses** are use cases. A line from an actor to an ellipse means that actor performs that use case.
- **A solid arrow with a hollow triangle** (`Manager ──▷ Agent`) is *generalisation*: a Manager can do everything an Agent can do.
- **A dashed arrow labelled `<<include>>`** means the use case always uses the other one. Example: *Submit Support Request* `<<include>>` *Validate Request Fields* — a request can never be submitted without its fields being validated; and *Assign Request to Agent* `<<include>>` *Record Assignment Change* — every assignment must be recorded (Business Rule 2).
- **A dashed arrow labelled `<<extend>>`** means the use case is optional and happens only in a certain condition. Example: *Attach File / Image* `<<extend>>` *Submit Support Request* — attaching is optional; and *Reopen Closed Request* `<<extend>>` *Update Request Status* — reopening happens only for a closed request, through an explicit reopening event.

---

## 5. Detailed Use Case Specifications

Each full specification follows the same template: ID and name, actor(s), priority and traced requirements, trigger, preconditions, postconditions, main (success) flow, alternative flows, exception flows, business rules, and acceptance criteria.

### 5.1 UC-05 — Submit Support Request ★ Main Use Case 1

| Field | Value |
|---|---|
| **ID / Name** | UC-05 — Submit Support Request |
| **Primary actor** | Customer |
| **Secondary actor** | — (none; the E-mail Service is not involved here) |
| **Priority** | Must |
| **Requirements** | FR-06 (create a request with title, description, category, urgency), FR-07 (attach files/images — see UC-06), FR-08 (the new request appears in the customer's list) |
| **Trigger** | The customer chooses "New Request" / "Submit Request". |
| **Preconditions** | 1. The customer has registered and verified their e-mail (FR-02, FR-03). 2. The customer is logged in (UC-03). 3. The request form is available. |
| **Postconditions (success)** | 1. A new request is stored with status **Open**. 2. The request has a title, description, category, urgency level, customer, creation date/time, and no assignee yet. 3. Any attached files/images are stored with the request. 4. The request appears in the customer's own list (UC-07) and in the manager's unassigned list (UC-16). |
| **Postconditions (failure)** | No request is created; nothing is stored. The customer stays on the form with the data they already entered, except the rejected fields are marked. |

#### Main flow — success scenario

1. The customer opens the "New Request" form.
2. The system displays the form: Title, Description, Category (list of categories), Urgency level (Low / Medium / High), and an optional file/image attachment area.
3. The customer enters the Title, e.g. *"Cannot log in after password change"*.
4. The customer writes the Description: what happened, when, and what they have already tried.
5. The customer selects a Category, e.g. *Account*, *Technical*, *Billing*, *General*.
6. The customer selects an Urgency level: Low, Medium or High.
7. *(Optional)* The customer attaches relevant files/images (UC-06, `<<extend>>`).
8. The customer submits the form.
9. The system validates the fields (`<<include>>` Validate Request Fields): Title and Description are not empty, Category is one of the allowed categories, Urgency is one of the three levels.
10. The system creates the request with status **Open**, records the customer and the creation time, and stores the attachments with it.
11. The system shows a confirmation: request number, title, status Open, and a message such as *"Your request has been registered. You can track it in My Requests."*

#### Alternative flows

| ID | Condition | Flow |
|---|---|---|
| 5.1-A1 | Customer attaches a file/image | Step 7 is performed (UC-06). The system checks the file type and size; if the file is accepted, it is attached. If it is rejected, see exception 5.1-E3. The main flow continues at step 8. |
| 5.1-A2 | Customer cancels before submitting | The customer leaves the form. No request is created. Any draft is discarded (the system does not have to keep drafts in this version). |

#### Exception flows

| ID | Condition | System response |
|---|---|---|
| 5.1-E1 | A required field is empty, or Category / Urgency is not selected | The system does **not** create the request. It returns to the form, highlights the missing field(s), and shows: *"Please fill in all required fields."* The customer corrects the field(s) and resubmits (back to step 8). Acceptance criterion AC-05. |
| 5.1-E2 | Title or Description is too long / contains only spaces | Same as E1: rejected, the field is highlighted, the customer corrects it. |
| 5.1-E3 | Attached file is of a forbidden type or too large | The system rejects only that file, shows why, and lets the customer remove it or choose another file. The rest of the form is kept. The customer may submit without the attachment. |
| 5.1-E4 | Customer is not logged in, or e-mail is not verified | The system redirects to login / verification (UC-03, UC-02). No request is created. This is FR-03. |
| 5.1-E5 | System / database error while saving | The system shows *"The request could not be saved. Please try again."* No partial request is stored. |

#### Business rules

- **BR-1 (new request):** Every newly created request starts with status **Open**. There is no other initial status.
- **BR-2 (required fields):** Title, Description, Category and Urgency are all required (FR-06, AC-05).
- **BR-3 (attachments):** Attachments are optional (FR-07, Could). A request without attachments is a complete request.

#### Acceptance criteria (from AC-05)

- [ ] A customer can submit a request with all required information.
- [ ] A request with a missing required field is rejected, with the missing field identified.
- [ ] The newly created request receives the initial status **Open**.

---

### 5.2 UC-10 + UC-11 — Add Response Note and Update Request Status ★ Main Use Case 2

These two use cases are specified together because in the real workflow they are one job — *"handle the request"* — and because Business Rule 7 binds them: a request cannot move from In Progress to Answered without at least one response note.

| Field | Value |
|---|---|
| **ID / Name** | UC-10 — Add Response Note; UC-11 — Update Request Status |
| **Primary actor** | Support Agent (for their assigned requests); Support Manager (for any request, or for a request they handle directly — UC-18) |
| **Priority** | Must |
| **Requirements** | FR-17 (add response notes), FR-18 (update status according to the workflow), FR-09 (the customer sees the response), Business Rule 7 |
| **Trigger** | The agent opens an assigned request from their queue (UC-09) and decides to answer it or to change its status. |
| **Preconditions** | 1. The agent/manager is logged in (UC-03). 2. The request is assigned to this agent, or the actor is a Manager (FR-13, FR-14). 3. The request is **not** Closed — a closed request cannot be edited (Business Rule 3). If it is Closed, only reopening (UC-19) is possible. |
| **Postconditions (success)** | 1. The response note is stored with the request, the author and the time. 2. The request's status is the new, valid status, and the change is recorded in the request's history. 3. The customer can see the response and the new status (UC-07, UC-08). |
| **Postconditions (failure)** | The status is unchanged and no note is stored. |

#### Main flow — success scenario (answer a request)

1. The agent opens the request from their queue (UC-09). The system shows the request, its status, its history and its previous response notes.
2. The agent reads the customer's description and any additional information.
3. The agent changes the status from **Open** to **In Progress** (if it is still Open). This is the moment the agent takes ownership of the work.
4. The agent writes a response note: a clear, complete answer, or a request for more information, or the steps taken so far.
5. The agent saves the response note. The system stores it with the author and the time, and adds it to the response history.
6. The agent changes the status from **In Progress** to **Answered**.
7. The system checks the transition: `In Progress → Answered` is allowed **only if** at least one response note exists for this request (Business Rule 7). One exists (step 5), so the transition is allowed.
8. The system records the status change and shows the updated request: status **Answered**, with the response note visible.
9. The customer sees the response and the status **Answered** in My Requests (UC-07, UC-08).

#### Alternative flows

| ID | Condition | Flow |
|---|---|---|
| 5.2-A1 | Agent needs more information before answering | At step 4 the agent writes a response note asking a question (e.g. *"Please send a screenshot of the error"*), saves it, and leaves the status as **In Progress**. The customer is notified, adds the information (UC-08), and the agent continues later. |
| 5.2-A2 | Agent closes the request after it is answered | After step 8, when the customer confirms the problem is solved — or after the agent judges the work complete — the agent changes the status **Answered → Closed**. The system records the closure. |
| 5.2-A3 | Agent starts work but does not answer yet | The agent performs only step 3 (**Open → In Progress**). No response note is needed for this transition. |
| 5.2-A4 | Customer's problem is not solved by the first answer | The customer adds information (UC-08). The agent writes a new response note and, if needed, moves the request back **Answered → In Progress** to continue working on it. This transition is valid (see the state table in §6). |

#### Exception flows

| ID | Condition | System response |
|---|---|---|
| 5.2-E1 | Agent tries **In Progress → Answered** with no response note | The system **refuses** the transition and shows: *"A response note is required before a request can be marked as Answered."* The status stays **In Progress**. The agent must first add a note (UC-10) and then retry. This is Business Rule 7 and AC-07, and it is the main educational point of the project (README § Educational Focus). |
| 5.2-E2 | Agent tries an invalid transition, e.g. **Open → Answered** or **Open → Closed** or **Answered → Open** | The system refuses it and shows the allowed transitions from the current status. Only the transitions in §6 are valid. |
| 5.2-E3 | Agent tries to edit a **Closed** request | The system refuses: *"Closed requests cannot be edited."* (Business Rule 3.) Only an explicit reopening (UC-19) can make it editable again. |
| 5.2-E4 | Agent is not the assignee and is not a Manager | The system does not show the edit/response controls for that request. The agent can only view it if they are allowed to; they cannot answer it or change its status (FR-14, NFR-02). |
| 5.2-E5 | Response note is empty | The system does not save it and asks the agent to write the response. An empty note does not count as the required note for E1. |

#### Business rules

- **BR-7:** `In Progress → Answered` requires at least one response note.
- **BR-3:** Closed requests cannot be edited.
- **BR-4:** A closed request can only be reopened through an explicit reopening event (UC-19).
- Every status change is recorded in the request's history, with the old status, the new status, who changed it and when.

#### Acceptance criteria (from AC-07 and AC-08)

- [ ] An assigned agent can add a response note.
- [ ] A request cannot be marked as Answered without a response note.
- [ ] A closed request cannot be edited.
- [ ] Reopening is performed only through an authorised reopening action.

---

### 5.3 UC-12 — Assign Request to Agent ★ Main Use Case 3 (assignment)

Assignment is specified in full as well, because it is the mechanism that guarantees Business Rule 1 — *every request has exactly one responsible person* — and it is the Manager's central task.

| Field | Value |
|---|---|
| **ID / Name** | UC-12 — Assign Request to Agent |
| **Primary actor** | Support Manager |
| **Priority** | Must |
| **Requirements** | FR-13 (manager assigns requests), FR-14 (only one active assignee), FR-15 (record assignment changes), FR-20 (manager can assign to themselves) |
| **Trigger** | A new request arrives with status Open and no assignee, or a Manager opens the unassigned list. |
| **Preconditions** | 1. The manager is logged in (UC-03). 2. The request exists and is not Closed. 3. The chosen agent's account exists and is active. |
| **Postconditions (success)** | 1. The request has exactly one active assignee: the chosen agent. 2. The assignment change is recorded: request, previous assignee (if any), new assignee, manager who made the change, date/time (FR-15). 3. The request appears in that agent's queue (UC-09). 4. The request's status may be left as Open, or the manager may move it to In Progress — assignment by itself does not have to change the status. |
| **Postconditions (failure)** | The assignee is unchanged; nothing is recorded. |

#### Main flow — success scenario

1. The manager opens the list of all requests (UC-16) or the unassigned list.
2. The manager selects a request (status Open, no assignee).
3. The system shows the request details and a list of available agents.
4. The manager selects an agent — or selects themselves, to handle the request directly (UC-18, FR-20).
5. The manager confirms the assignment.
6. The system checks: the request is not Closed, and the agent exists and is active.
7. The system sets the request's active assignee to the chosen agent (`<<include>>` Record Assignment Change: the change is stored in the assignment history).
8. The system shows a confirmation, and the request now appears in that agent's queue (UC-09), sorted by urgency.

#### Alternative flows

| ID | Condition | Flow |
|---|---|---|
| 5.3-A1 | Manager assigns the request to themselves | Step 4: the manager chooses their own account. The rest of the flow is the same. The manager can then answer it as an agent (UC-10, UC-11). |
| 5.3-A2 | Request already has an assignee — reassign (UC-13) | The manager selects a different agent. The system ends the previous assignment, records the change (previous assignee → new assignee, who and when), and sets the new assignee. At any moment there is still only **one** active assignee (FR-14). |

#### Exception flows

| ID | Condition | System response |
|---|---|---|
| 5.3-E1 | Request is Closed | The system refuses the assignment: a closed request has no assignee work to do. Reopen it first (UC-19) if it must be worked on again. |
| 5.3-E2 | Chosen agent does not exist or is inactive | The system refuses and asks the manager to choose another agent. |
| 5.3-E3 | A non-manager tries to assign | The system does not show the assignment control at all (NFR-02, role-based access). Customers and Agents cannot assign requests. |

#### Business rules

- **BR-1:** Each request has only **one** active assigned person.
- **BR-2:** Every assignment change is recorded.
- **BR-5/6:** Assignment does not change the urgency rule: high-urgency requests still go to the top of the agent's queue (UC-09).

#### Acceptance criteria (from AC-06)

- [ ] A manager can assign a request to an agent.
- [ ] Each request has only one active assignee.
- [ ] Assignment changes are recorded.

---

### 5.4 Brief specifications — all other use cases

Each entry gives the actor, trigger, pre/postconditions and the normal flow in short form. They are complete enough to implement or to test against; only the three main use cases above are written in the full template, as the project specification asks for two main use cases in detail.

#### UC-01 — Register Account

- **Actor:** Customer (a visitor who does not have an account yet). **Priority:** Must. **FR:** FR-01, FR-02.
- **Trigger:** Visitor chooses "Register".
- **Preconditions:** Visitor is not logged in; the e-mail address is not already registered.
- **Main flow:** 1. Visitor enters e-mail and password. 2. System validates the format and checks the e-mail is not a duplicate. 3. System creates the account (unverified), stores the password as a hash (NFR-01), and sends a verification link by e-mail (UC-02). 4. System shows *"Check your e-mail to verify your account."*
- **Exceptions:** Duplicate e-mail → rejected (AC-01). Invalid e-mail / weak password → rejected with the reason shown. **Postcondition:** An unverified account exists; the user cannot yet access protected features (FR-03).

#### UC-02 — Verify E-mail Address

- **Actor:** Customer. **Priority:** Must. **FR:** FR-02, FR-03, FR-22.
- **Trigger:** Customer clicks the verification link in the e-mail.
- **Main flow:** 1. Customer opens the link. 2. System checks the link: valid and not expired. 3. System marks the account verified. 4. Customer can now log in (UC-03).
- **Exceptions:** Expired or invalid link → rejected (AC-02); the customer can ask for a new link (UC-20).

#### UC-03 — Log In

- **Actor:** Customer, Support Agent, Support Manager. **Priority:** Must. **FR:** FR-04, NFR-02, NFR-03.
- **Main flow:** 1. User enters e-mail and password. 2. System checks the credentials and that the e-mail is verified. 3. System opens the user's home page according to their role (customer: My Requests; agent: My Queue; manager: All Requests).
- **Exceptions:** Wrong credentials → rejected. After **five** consecutive failed attempts, login is blocked for **15 minutes** (NFR-03, AC-03). Unverified account → login refused until verification (FR-03).

#### UC-04 — Reset Forgotten Password

- **Actor:** Customer, Agent, Manager. **Priority:** Must. **FR:** FR-05, NFR-04.
- **Main flow:** 1. User chooses "Forgot password" and enters their e-mail. 2. System sends a secure, time-limited, single-use reset link. 3. User opens the link and sets a new password. 4. System stores the new hashed password; the link cannot be used again.
- **Exceptions:** Expired or already-used link → rejected (AC-04). Unknown e-mail → the system does not reveal whether the e-mail exists (security practice); it shows the same generic message.

#### UC-06 — Attach File / Image to Request

- **Actor:** Customer. **Priority:** Could. **FR:** FR-07. **Relationship:** `<<extend>>` UC-05.
- **Main flow:** During UC-05 (or while adding information to an open request, UC-08), the customer chooses a file/image, the system checks its type and size, stores it with the request, and shows it in the request's attachments.
- **Exceptions:** Forbidden type or too large → only that file is rejected (see 5.1-E3).

#### UC-07 — View My Requests and Their Statuses

- **Actor:** Customer. **Priority:** Must. **FR:** FR-08.
- **Main flow:** Customer opens "My Requests". The system lists only that customer's requests, each with its title, category, urgency, status, assignee (if any) and last update. Closed requests are shown separately from active requests (Business Rule 8).
- **Exceptions:** None — an empty list is shown as *"You have no requests yet."*

#### UC-08 — View Responses and Add Additional Information

- **Actor:** Customer. **Priority:** Must. **FR:** FR-09.
- **Main flow:** 1. Customer opens one of their requests (UC-07). 2. System shows the response history (all response notes, with author and time). 3. If the request is open (not Closed), the customer can add additional information as a new note and/or attach a file (UC-06). 4. The agent sees the new information.
- **Exceptions:** Request is Closed → the customer can view it but cannot add information (Business Rule 3).

#### UC-09 — View Assigned Request Queue

- **Actor:** Support Agent (Manager inherits it for their own assignments). **Priority:** Must. **FR:** FR-16.
- **Main flow:** Agent opens "My Queue". The system shows the agent's open assigned requests, sorted by urgency (High first).
- **Special rule (Business Rules 5–6):** High-urgency requests appear at the top. **If any high-urgency requests exist in the agent's queue, only those high-urgency requests are displayed.** The agent must clear them before the other requests become visible. This follows the wording in `README.md` and `docs/requirements.md` §4. Note on wording: the team leader's statement (§2.3) phrases this as *"if all high-urgency requests are in the queue…"* — read literally that would be trivial (if every request is high-urgency, only high-urgency ones are shown). The intended rule, as in the README/requirements, is the "if any" version above. If the team leader meant the literal version, this use case is unchanged; the point is flagged for confirmation in §10, item 6.
- **Exceptions:** No assigned requests → empty queue message.

#### UC-13 — Change Assignment / Reassign Request

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-13, FR-14, FR-15.
- **Main flow:** Same as UC-12, alternative flow 5.3-A2: the manager chooses a different agent for a request that already has one. The previous assignment is ended, the change is recorded, and the new agent becomes the single active assignee.

#### UC-14 — Create Support Agent Account

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-10.
- **Main flow:** 1. Manager chooses "Create Agent". 2. Manager enters the agent's e-mail and password / or the agent's details. 3. System validates and creates an account with role Agent. 4. The new agent can log in (UC-03) and is available for assignment (UC-12).
- **Exceptions:** Duplicate e-mail → rejected.

#### UC-15 — Promote Customer to Support Agent

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-11, FR-12.
- **Main flow:** 1. Manager selects an existing customer account. 2. Manager changes the role from Customer to Agent. 3. System records the role change. The user can now log in as an Agent and receive assignments.
- **Exceptions:** The customer themselves cannot request or perform this change (FR-12); the control is only visible to a Manager.

#### UC-16 — Monitor All Requests

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-19.
- **Main flow:** Manager opens "All Requests". The system shows every request, with status, urgency, assignee, and last response. The manager can filter by status, urgency, category or assignee, and can open any request to read its history.
- **Postcondition:** The manager has a complete view of the support process; no separate edit is performed by this use case itself.

#### UC-17 — Generate Request Report

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-21.
- **Main flow:** 1. Manager chooses a date range (from … to …). 2. System counts, for that range: number of Open requests, number of Closed requests, number of Answered requests. 3. System shows the report (and, if implemented, allows it to be printed/exported).
- **Exceptions:** Invalid date range (end before start) → rejected with a message; empty range → a report with zeros.

#### UC-18 — Handle Request Directly (Manager)

- **Actor:** Support Manager. **Priority:** Must. **FR:** FR-20.
- **Main flow:** Manager assigns a request to themselves (UC-12, alternative 5.3-A1) and then handles it exactly as an Agent would: UC-10 (response note) and UC-11 (status update). This is why the Manager inherits the Agent's use cases in the diagram.

#### UC-19 — Reopen Closed Request

- **Actor:** Support Manager (or the assigned Agent, if the team decides — to be confirmed in review; the Manager is the safe default). **Priority:** Must. **Business Rule 4.**
- **Relationship:** `<<extend>>` UC-11.
- **Main flow:** 1. Actor opens a Closed request. 2. Actor chooses the explicit action "Reopen". 3. System records a reopening event (who, when, why) and changes the status from **Closed** to **Open** (or to In Progress, as the team decides — this must be fixed in `docs/analysis.md`). 4. The request becomes editable again.
- **Exceptions:** A closed request cannot be reopened by simply editing it or by changing its status in the normal way — only through this explicit event.

#### UC-20 — Resend E-mail Verification Link

- **Actor:** Customer. **Priority:** Should. **FR:** FR-22.
- **Main flow:** A customer whose account is still unverified asks for a new link. The system sends a fresh verification link to the registered e-mail (UC-02) and invalidates the old one.
- **Exceptions:** Account already verified → the system says so and sends no link.

---

## 6. Request Status Workflow (for reference)

This is the state machine the use cases must respect. It is defined in `docs/requirements.md` §5 and is the educational focus of the project; the Activity Diagram (`docs/analysis.md`) and the tests (`docs/tests.md`) must cover every transition here.

| From → To | Allowed? | Condition / Use case |
|---|---|---|
| (new) → Open | Yes — initial state | UC-05 |
| Open → In Progress | Yes | UC-11 |
| Open → Answered | **No** | Must go through In Progress, and needs a note |
| Open → Closed | **No** | Must be Answered first (in this project's workflow) |
| In Progress → Answered | Yes, **only with ≥ 1 response note** | UC-10 + UC-11, BR-7 |
| In Progress → Open | Yes | UC-11 (back to the queue, e.g. waiting for the customer) — to be confirmed by the team in analysis |
| In Progress → Closed | **No** | Must be Answered first |
| Answered → Closed | Yes | UC-11 |
| Answered → In Progress | Yes | UC-11 (customer's problem not solved, work continues) |
| Answered → Open | **No** | Use Answered → In Progress instead |
| Closed → Open / In Progress | Yes, **only via UC-19 Reopen** | Explicit reopening event, BR-4 |
| Closed → (any edit) | **No** | BR-3 |

> **Note for the team:** two points in this table are marked *"to be confirmed"* (In Progress → Open, and the target status of a reopened request). They are decisions for `docs/analysis.md`, not contradictions in this document — the use cases above do not depend on them. Please fix them in analysis and update this table if they change.

---

## 7. Business Rules — traceability

| Rule (README / Requirements) | Rule | Enforced by |
|---|---|---|
| BR-1 | Each request has only one active assigned person. | UC-12, UC-13, FR-14 |
| BR-2 | Every assignment change is recorded. | UC-12 `<<include>>` Record Assignment Change, FR-15 |
| BR-3 | Closed requests cannot be edited. | UC-10/UC-11 exception E3, UC-08 exception, FR / AC-08 |
| BR-4 | A closed request can only be reopened through an explicit reopening event. | UC-19 |
| BR-5 | High-urgency requests appear at the top of the agent's queue. | UC-09 |
| BR-6 | If high-urgency requests exist in an agent's queue, only those are displayed. | UC-09 |
| BR-6 note | The project statement (§2.3) phrases BR-6 as "if *all* high-urgency requests are in the queue…". See UC-09 for why the "if any" reading from the README/requirements is used here, and §10 item 6 for confirmation. | — |
| BR-7 | A request cannot move from In Progress to Answered without at least one response note. | UC-10 + UC-11, exception 5.2-E1, AC-07 |
| BR-8 | Closed requests are listed separately from the active queue. | UC-07, UC-09, UC-16 |

---

## 8. Traceability Matrix — Requirements → Use Cases

Every Must requirement from `docs/requirements.md` is covered by at least one use case. (NFRs are not use cases; they are constraints on all use cases, listed in §9.)

| Requirement | Use case(s) |
|---|---|
| FR-01 Register | UC-01 |
| FR-02 Send verification link | UC-01, UC-02 |
| FR-03 No access before verification | UC-02, UC-03, UC-05 E4 |
| FR-04 Login | UC-03 |
| FR-05 Password reset | UC-04 |
| FR-06 Create request | UC-05 |
| FR-07 Attachments | UC-06 |
| FR-08 View own requests | UC-07 |
| FR-09 View responses / add information | UC-08 |
| FR-10 Create agent account | UC-14 |
| FR-11 Promote customer to agent | UC-15 |
| FR-12 Customer cannot change own role | UC-15 (exception), UC-14 |
| FR-13 Manager assigns requests | UC-12, UC-13 |
| FR-14 Only one active assignee | UC-12, UC-13 |
| FR-15 Record assignment changes | UC-12 `<<include>>` |
| FR-16 Agent queue in priority order | UC-09 |
| FR-17 Add response notes | UC-10 |
| FR-18 Update status by workflow | UC-11, UC-19 |
| FR-19 Manager monitors all requests | UC-16 |
| FR-20 Manager handles requests directly | UC-18, UC-12 A1 |
| FR-21 Reports by date range | UC-17 |
| FR-22 Resend verification link | UC-20 |

---

## 9. Non-Functional Constraints on the Use Cases

These apply to all use cases above (NFR-01 … NFR-10):

- **Security:** passwords are stored hashed (NFR-01); features are shown only for the user's role (NFR-02); login is blocked for 15 minutes after 5 failed attempts (NFR-03); reset links are secure, time-limited and single-use (NFR-04).
- **Language and layout:** the interface is Persian, RTL (NFR-05), responsive for desktop, tablet and mobile (NFR-06), and simple and understandable (NFR-07).
- **Reliability:** request and response data are preserved reliably (NFR-08); normal operations have acceptable response times (NFR-10).
- **Maintainability:** the code is organised for future development (NFR-09) — this is why the use cases are separated cleanly here, so that each one maps to a small, testable part of the design.

---

## 10. Open Points for Team Review

1. **Reopen target status (UC-19, §6):** does a reopened request go back to Open or to In Progress? Decide in analysis.
2. **In Progress → Open:** is this transition allowed? Decide in analysis.
3. **Who may reopen (UC-19):** Manager only, or also the assigned Agent? The Manager-only default is used here; confirm with the team leader.
4. **Categories:** the exact list of request categories (Account / Technical / Billing / General is a proposal in UC-05) must be fixed with the team.
5. **Notifications:** the Requirements document does not require e-mail notifications when a response is added or a request is assigned. If the team wants them, they should be added as a new requirement first, not silently added here.
6. **BR-6 wording (UC-09, §7):** confirm with the team leader whether the rule is "if *any* high-urgency request exists, show only high-urgency ones" (README/requirements) or the literal wording of the project statement (§2.3). The design in this document uses the first reading.

---

## Appendix A — Glossary

| Term | Meaning |
|---|---|
| Request / Ticket | A customer's support request, with title, description, category, urgency, status, assignee and history. |
| Response note | A written answer or comment by an Agent/Manager on a request. At least one is required before Answered. |
| Assignment history | The recorded list of who was assigned to a request, when, and by whom. |
| Queue | An agent's list of open assigned requests, in urgency order. |
| Actor | A role that interacts with the system (Customer, Agent, Manager, E-mail Service). |
| `<<include>>` | The included use case always happens as part of the other. |
| `<<extend>>` | The extending use case happens only in a certain condition. |

## Appendix B — What to do next

1. Team review of this document and the diagram (especially the open points in §10).
2. Khodaveusi: use UC-05, UC-10/UC-11 and UC-12 as the basis for the Activity Diagram and the conceptual domain model (`docs/analysis.md`) — the status workflow in §6 is the main input.
3. Abasi: use the same use cases as the basis for the Class Diagram and Sequence Diagram (`docs/design.md`) — UC-05 (create), UC-12 (assign) and UC-10/UC-11 (respond + change status) are the three sequences to model first.
4. Keep this document, `vision.md` and `requirements.md` consistent: if a requirement changes, update the traceability matrix in §8 in the same change.

---

*End of document — docs/usecases.md, v1.0, Amir Hossein Dehghani.*
