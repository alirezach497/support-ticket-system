# Test Plan
Tool: pytest — run: `python -m pytest -v`

| ID | Scenario | Type | Expected | Function |
|---|---|---|---|---|
| T-01 | Valid creation | normal | status Open | test_create_valid |
| T-02 | Empty title | error | rejected | test_create_empty_title_rejected |
| T-03 | Priority 4 | boundary | rejected | test_create_invalid_priority_rejected |
| T-04 | Answer without note | error | rejected | test_answer_without_note_rejected |
| T-05 | Start without owner | error | rejected | test_unassigned_cannot_start |
| T-06 | Change owner | normal | event stored | test_reassign_is_recorded |
| T-07 | Unknown agent | error | rejected | test_unknown_agent_rejected |
| T-08 | Edit closed ticket | error | rejected | test_closed_is_read_only |
| T-09 | Reopen closed / not closed | normal and error | Open / rejected | test_reopen, test_reopen_non_closed_rejected |
| T-10 | All 16 transition pairs | legal and illegal | change_status accepts 3, rejects 13 | test_every_transition |
| T-11 | Order and urgent queue | normal | only High in queue | test_queue_order_and_high_only |
| T-12 | Queue without High | boundary | all, in order | test_queue_without_high_shows_all |
| T-13 | No overlap | normal | two disjoint lists | test_closed_list_does_not_overlap_open_list |
| T-14 | Boundary day and empty period | boundary | correct counts | test_report_counts_and_boundaries |
| T-15 | Reversed period | error | rejected | test_report_reversed_range_rejected |

## Execution results
| Date | Run by | Command | Passed | Failed |
|---|---|---|---|---|
| | | `python -m pytest -v` | | |

Expected: 31 tests (16 are transition cases). NFR-01 to NFR-03 are not tested yet.
