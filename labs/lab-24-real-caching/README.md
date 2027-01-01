# Lab 24: A cache and a stampede guard with the real Django cache API

Real-Django layer for lesson 17 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 12 minutes. Run commands from the playground root. This lab runs **real Django** with its local-memory cache backend and pytest-django in a child process.

## Task

Open `cache_layer.py`.

1. `courier_totals()`: cache the answer with `cache.get_or_set` for 60 seconds. The first call runs 1 statement, the next calls 0.
2. `invalidate_totals()`: delete the key, so the next read is fresh.
3. `refresh_with_lock(key, compute, ...)`: take a lock with `cache.add` (only one caller wins). The winner computes, stores the value and always releases the lock. A caller that loses the lock does not compute and returns the stale value.
4. Run `python -m checks lab-24`.

## What this lab shows, and what it does not

Shown: the cache API calls, cache-hit query counts, invalidation, and the lock protocol. Not shown: a shared cache between processes. The local-memory backend lives inside one process, so it cannot show two workers racing; with Redis, `cache.add` is atomic across processes (lesson 17 explains the limit).

## Expected result

The check prints `PASS lab-24`. A failing check names the test and gives a hint.

## Check yourself

```
python -m checks lab-24
```

The reference answer is in `solutions/lab-24-real-caching/`: open it after you pass the check.
