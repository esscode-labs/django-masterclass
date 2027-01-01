# Django at Scale: Architecture, Queries, Tasks: playground

For use with the course. Synthetic data, fictional company and app (Rookhill Dispatch, a parcel dispatch service; the domain is `dispatch.example.test`).

Practice repository for the advanced Django course: layers and boundaries, query performance, background work you can trust, API craft, and hardening and operations. It has **two layers**, and the README says plainly which is which.

**Layer 1: offline scanners and simulations (labs 1 to 18).** They use only the Python standard library: no network, no server, no key, and Django, Django REST framework and Celery are not needed. Each lab is a small checker or simulation you write: it reads the text of a project file with the standard `ast` module, or runs against an in-memory `sqlite3` database or a tiny function. A scanner checks the shape of code against a course rule, so a pattern that is legal but not matched by the rule can pass; the lesson says so where it matters.

**Layer 2: real Django (labs 19 to 24).** These labs install and run **Django 5.2, Django REST framework, Celery and pytest-django** at the versions pinned in `requirements.txt`. Your code runs against a real ORM, real migrations, real transactions, a real Celery task in eager mode, a real DRF viewset through its test client, and the real Django cache API. The database is in-memory SQLite and the cache is local memory, so the layer is honest about its limits: SQLite ignores `select_for_update()` (no lock, nobody waits), Celery eager mode has no broker and cannot lose a message, and one process cannot race itself. The README of each real lab lists what it does not show; the course app targets PostgreSQL, whose plans and locks differ.

The rules the checks use (for example: a view never touches `.objects`, a task is queued after the commit, a webhook is verified with a timing-safe compare) are **course rules** so that you can test your code. Check the documentation of your Django, DRF and Celery versions before you rely on any of them.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs the pinned requirements by itself).
3. In the terminal run `python -m checks all`. You should see 24 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt` (this installs Django, DRF, Celery and pytest-django; labs 1 to 18 run without them, labs 19 to 24 need them).
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lab with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `data/fixtures/dj/lab-NN/`: the scenarios the layer-1 checks use; the expected answers sit next to them.
- `real/`: the small Django project the real labs run against (`realproj/` settings, `dispatch/` models and a real migration, `tests/` the behaviour tests). You do not edit it; your files stay in `labs/`.
- `solutions/`: the reference solutions. Open them only after you try.
- `checks/`: `python -m checks lab-03` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `--solutions` checks the reference solutions. `checks/real.py` runs the real tests in a child process.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, shared files are byte-identical to the sibling playground `django-first-app-safely`.

## Labs

| Lab | Lesson | Folder | You write |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-layers/` | `layer_scan.py` |
| 02 | 2 | `labs/lab-02-services-selectors/` | `service_audit.py` |
| 03 | 3 | `labs/lab-03-feature-flags/` | `flag_lint.py` |
| 04 | 4 | `labs/lab-04-query-plans/` | `plan_tool.py` |
| 05 | 5 | `labs/lab-05-n-plus-one/` | `orders_query.py` |
| 06 | 6 | `labs/lab-06-transactions/` | `stock.py` |
| 07 | 7 | `labs/lab-07-task-scan/` | `task_scan.py` |
| 08 | 8 | `labs/lab-08-idempotency/` | `once.py` |
| 09 | 9 | `labs/lab-09-scheduled-jobs/` | `schedule.py` |
| 10 | 10 | `labs/lab-10-drf-scan/` | `drf_scan.py` |
| 11 | 11 | `labs/lab-11-limits-etag/` | `limits.py` |
| 12 | 12 | `labs/lab-12-webhook-verify/` | `webhook.py` |
| 13 | 13 | `labs/lab-13-test-review/` | `test_review.py` |
| 14 | 14 | `labs/lab-14-risk-map/` | `risk_map.py` |
| 15 | 15 | `labs/lab-15-observability/` | `obs.py` |
| 16 | 16 | `labs/lab-16-capstone-cp1/` | `selectors.py`, `services.py`, `views.py` |
| 17 | 16 | `labs/lab-17-capstone-cp2/` | `tasks.py`, `api.py`, `webhooks.py`, `logs.py` |
| 18 | 16 | `labs/lab-18-capstone-score/` | nothing: it grades labs 16 and 17 (code shape) |
| 19 | 6 | `labs/lab-19-real-transactions/` | `services.py` (real ORM, atomic, F, select_for_update) |
| 20 | 5 | `labs/lab-20-real-query-budget/` | `feed.py` (real query budget) |
| 21 | 7, 8 | `labs/lab-21-real-celery-eager/` | `tasks.py` (real Celery task, retries, idempotency) |
| 22 | 10, 11 | `labs/lab-22-real-drf-scoping/` | `api.py` (real DRF viewset) |
| 23 | 16 | `labs/lab-23-real-score/` | nothing: it grades labs 19 to 22 and 24 (behaviour) |
| 24 | 17 | `labs/lab-24-real-caching/` | `cache_layer.py` (real cache API, stampede guard) |

Lessons 1 to 15 match labs 1 to 15. Lesson 16 is the capstone: two checkpoints (labs 16 and 17) and two scores: lab 18 reads code shape (three grades out of 100), lab 23 runs your real labs (three grades out of 100). The goal is 100, 100, 100 on both. Lesson 17 (caching) has lab 24; it sits in section 2 after lesson 6.

## For the course authors

Shared files are copied, never imported across folders: `harness/`, `checks/__init__.py`, `__main__.py`, `run.py`, `lib.py`, `pytest.ini`, the ignore file, `templates/evidence.md` and the two small test helpers are byte-identical to the playground `django-first-app-safely` (`tests/test_shared_and_data.py` guards them). `requirements.txt` is no longer shared: it pins Django, DRF, Celery and pytest-django for the real layer. `checks/vlib.py`, `checks/capstone.py`, `checks/real.py`, `checks/labs.py` and `checks/lab_NN.py` are specific to this course.

## Troubleshooting

- `No module named checks`: run commands from the playground root folder (the one with this README).
- A real lab says packages are not installed: run `pip install -r requirements.txt` inside your virtual environment.
- A check says a file is missing: you are in the wrong folder, or you deleted a starter file. Restore it from the repository.
- Lab 18 reports findings: they belong to labs 16 and 17. Lab 23 reports failing tests: they belong to labs 19 to 22 and 24.
