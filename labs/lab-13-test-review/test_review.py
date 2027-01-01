"""Lab 13 starter: review a pytest file (source text) for weak tests.

Only functions whose name starts with "test_" are looked at. Return a sorted list of "name:CODE" strings.
  NO_ASSERT        the function has no `assert` statement and no `with pytest.raises(...)` block
  SLEEPS           it calls time.sleep (a call whose attribute is `sleep`)
  REAL_NETWORK     it calls requests.get, requests.post, httpx.get, httpx.post or urlopen (attribute or name)
  UNSEEDED_RANDOM  it calls random.random, random.randint, random.choice or random.shuffle
"""

import ast


def review(source):
    found = set()
    # TODO: walk the test functions and apply the four rules
    return sorted(found)
