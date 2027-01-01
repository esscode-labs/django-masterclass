# Lab 23: The behaviour score

Lesson 16 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 3 minutes. Run commands from the playground root.

## Task

1. This lab has no starter file. It grades labs 19 to 22 and lab 24.
2. Run `python -m checks lab-23`. It prints three scores out of 100: data (labs 19, 20 and 24), background work (lab 21) and API (lab 22).
3. Every failing real test lowers its group and is named.
4. The goal is 100, 100, 100.

## How it differs from lab 18

Lab 18 reads the text of your capstone files against fifteen rules: a legal pattern it does not recognise can pass or fail. Lab 23 runs your code against real Django, Celery and DRF, so each point is a behaviour that happened. Both are course scores on a small project, not an audit of a production system.

## Expected result

The check prints `PASS lab-23`.

## Check yourself

```
python -m checks lab-23
```
