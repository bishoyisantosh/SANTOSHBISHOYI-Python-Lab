# SLA backlog audit

A service-desk learning project: rank open and pending tickets by elapsed time divided by an illustrative priority target. Exactly at the deadline is due soon; strictly past it is breached. Time zones are normalized to UTC. Closed tickets are validated but excluded from backlog. All tickets are fictional. This simplified SLA uses elapsed clock hours, not business calendars or paused time.

```sh
python audit.py tickets.csv --as-of 2026-12-28T12:00:00Z
python -m unittest -v
```

Requires Python 3.10+; no external packages.
