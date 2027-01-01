"""Lab 3 starter: lint a feature flag registry.

`flags` is a list of dicts with the keys name, owner, expires_day (a day number or None) and permanent (True or False).
`today` is a day number. Return a sorted list of "name:CODE" strings (empty when fine).
  BAD_NAME   the name does not start with "enable_" or "kill_"
  NO_OWNER   the owner is missing or an empty string
  NO_EXPIRY  expires_day is None and the flag is not permanent
  EXPIRED    expires_day is a number smaller than today (a permanent flag is never expired)
"""


def lint(flags, today):
    found = set()
    # TODO: apply the four rules to every flag
    return sorted(found)
