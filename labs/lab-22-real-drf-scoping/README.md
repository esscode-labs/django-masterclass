# Lab 22: A real DRF viewset, scoped to the courier

Real-Django layer for lessons 10 and 11 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 14 minutes. Run commands from the playground root. This lab runs **real Django REST framework** (the pinned version) through its test client.

## Task

Open `api.py`. The starter uses `fields = "__all__"`, an unscoped queryset and the project default permission, which is `AllowAny` on purpose.

1. Permission: refuse anonymous requests.
2. Scope: a courier lists and opens only their own orders; someone else's order is a 404.
3. Serializer: exactly the fields `id`, `ref`, `status`; `status` is read-only; the courier is set on the server in `perform_create`.
4. Pagination: a page-number class with `?page_size=` allowed and capped at 100.
5. Budget: the list costs at most 3 statements.
6. Run `python -m checks lab-22`.

## What this lab shows, and what it does not

Shown: the real request path (routing, authentication by the test client, permission, queryset, serializer, pagination) and the real response. Not shown: throttling, ETag and versioning (lesson 11 teaches them; a token-bucket needs a cache and a clock), real login and tokens.

## Expected result

The check prints `PASS lab-22`. A failing check names the test and gives a hint.

## Check yourself

```
python -m checks lab-22
```

The reference answer is in `solutions/lab-22-real-drf-scoping/`: open it after you pass the check.
