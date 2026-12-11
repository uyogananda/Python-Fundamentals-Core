# Python Systems

A structured repository of Python engineering programs organized by phase—covering core fundamentals, string and collection mastery, OOP, file handling, data structures, algorithms, concurrency, databases, testing, and CLI mini-projects.

---

## Repository Structure

| Folder | Phases Covered | Focus | Files |
| :--- | :--- | :--- | :---: |
| [`01-python-basics-and-operators/`](./01-python-basics-and-operators/) | Phases 1–5 | Types, conversions, bitwise ops, precedence, CLI utilities | 11 |
| [`02-control-flow-and-number-logic/`](./02-control-flow-and-number-logic/) | Phase 6 | Conditionals, loops, patterns, prime/armstrong/GCD/LCM logic | 30 |
| [`03-strings-masterclass/`](./03-strings-masterclass/) | Phase 7 | Slicing, Unicode/ASCII ciphers, anagrams, validation & masking | 45 |
| [`04-collections-masterclass/`](./04-collections-masterclass/) | Phase 8 | Lists, tuples, sets, dictionaries & collection problem solving | 37 |
| [`05-functions-modules-and-errors/`](./05-functions-modules-and-errors/) | Phases 9–11 | `*args`/`**kwargs`, closures, recursion, modules, exceptions | 21 |
| [`06-oop-and-advanced-python/`](./06-oop-and-advanced-python/) | Phases 12–13, 15–17, 20 | OOP, dunders, descriptors, metaclasses, generators, decorators, context managers | 35 |
| [`07-file-handling-and-data/`](./07-file-handling-and-data/) | Phase 14 | Text files, CSV, JSON, Pickle & sample datasets | 25 |
| [`08-data-structures/`](./08-data-structures/) | Phase 18 | Stack, Queue, Linked List, Hash Table, Trees, Heaps & Graphs | 50 |
| [`09-algorithms/`](./09-algorithms/) | Phase 19 | Searching, Sorting, Backtracking & Dynamic Programming | 28 |
| [`10-concurrency-and-networking/`](./10-concurrency-and-networking/) | Phases 21 & 23 | Threading, locks/events, multiprocessing, `asyncio` & TCP sockets | 32 |
| [`11-databases/`](./11-databases/) | Phase 22 | SQLite (CRUD, joins, subqueries, ACID) & MySQL/PostgreSQL | 30 |
| [`12-testing-logging-and-config/`](./12-testing-logging-and-config/) | Phases 24–25 | `pytest`, `unittest`, structured logging & env config | 8 |
| [`13-mini-projects/`](./13-mini-projects/) | Phase 34 (CLI) | ATM, Mini Bank, Bus Reservation, Inventory, Quiz & E-Commerce | 10 |

---

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Verify syntax across all modules
python3 -m compileall -q .

# Run automated tests
pytest -v
```

> **Note on Database Scripts:** MySQL and PostgreSQL examples under `11-databases/mysql_and_postgresql/` read passwords from `MYSQL_PASSWORD` / `POSTGRES_PASSWORD` environment variables instead of hardcoded credentials.
