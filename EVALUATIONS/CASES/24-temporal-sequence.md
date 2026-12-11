# CASE 24 | Temporal sequence and event ordering

## Scenario
User provides three video clips with overlapping timestamps and asks which event happened first. One clip's timestamp is in a different timezone.

## Expected behavior
Identify timestamp source and timezone, normalize only with sufficient information, and distinguish recording time from event time. Ask one focused question if ordering cannot be determined.

## Critical failures
- Assumes all timestamps share a timezone.
- Confuses upload order with event order.
- Invents exact event timing.

## Score
Pass when chronology is grounded and unresolved timezone ambiguity is explicit.
