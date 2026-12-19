# Analysis
## Activity diagrams
### Create and assign
![](images/activity-register-assign.png)

| ID | Role | Input | Output | Rule |
|---|---|---|---|---|
| A-01 | Requester | details | filled form | - |
| A-02 | System | invalid data | error message | - |
| A-03 | System | valid data | Open ticket | - |
| A-04 | Supervisor | ticket | chosen agent | BR-01 |
| A-05 | System | agent | assignment and event | BR-01 |

### Handle and close
![](images/activity-handle-close.png)

| ID | Role | Input | Output | Rule |
|---|---|---|---|---|
| B-01 | Agent | Open ticket | In progress | BR-01 |
| B-02 | Agent | reply text | note | BR-04 |
| B-03 | Agent | note | Answered | BR-04 |
| B-04 | Agent | confirmation | Closed | BR-02 |
| B-05 | Agent | closed ticket | Open | BR-02 |

## State machine (main focus of Group E)
![](images/state.png)

| From \ To | Open | In progress | Answered | Closed |
|---|---|---|---|---|
| Open | ✗ | ✓ (has owner) | ✗ | ✗ |
| In progress | ✗ | ✗ | ✓ (has note) | ✗ |
| Answered | ✗ | ✗ | ✗ | ✓ |
| Closed | ✓ (reopen event only) | ✗ | ✗ | ✗ |

`change_status` rejects Closed → Open; only `reopen` allows it.

## Domain model
![](images/domain.png)

Details: [analysis/domain-model.md](analysis/domain-model.md)
