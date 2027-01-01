"""Reference key-hygiene helpers (the solution of lab 4): find token-shaped strings in text and redact them.

All token shapes in this playground are FAKE and invented for the course. Real tokens have their own shapes, which
change: check the docs for your platform and version. A scanner is a tripwire, not a vault: it finds shapes it knows.
Standard library only; no network.
"""

import re

PLACEHOLDER_HINTS = (
    "example",
    "placeholder",
    "changeme",
    "your-",
    "<",
    "xxxx",
    "redacted",
    "os.environ",
    "getenv",
)

# (kind, regex, group that holds the secret). First match on a line decides the kind.
PATTERNS = [
    ("oauth-access-token", re.compile(r"\b(ya29\.[A-Za-z0-9._-]{20,})"), 1),
    ("social-token", re.compile(r"\b(EAA[A-Za-z0-9]{30,})"), 1),
    ("bearer-token", re.compile(r"(?i)\bBearer\s+([A-Za-z0-9._~+/-]{20,})"), 1),
    (
        "key-assignment",
        re.compile(
            r"""(?i)\b(?:developer[_-]?token|dev[_-]?token|client[_-]?secret|refresh[_-]?token|access[_-]?token|api[_-]?key)\b"""
            r"""\s*[:=]\s*["']?([A-Za-z0-9._~+/-]{12,})["']?"""
        ),
        1,
    ),
]


def _real(value):
    low = value.lower()
    if any(h in low for h in PLACEHOLDER_HINTS):
        return False
    return any(c.isdigit() for c in value) and any(c.isalpha() for c in value)


def _hits(line):
    for kind, rx, grp in PATTERNS:
        for m in rx.finditer(line):
            if _real(m.group(grp)):
                yield kind, m.span(grp)


def find_secrets(text):
    """Return a list of (kind, line number) for lines that carry a token-shaped value. Never returns the value."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        first = next(_hits(line), None)
        if first:
            found.append((first[0], n))
    return found


def redact(text):
    """Replace every token-shaped value with [REDACTED], keep everything else (including the line count)."""
    out = []
    for line in text.split("\n"):
        spans = sorted({span for _, span in _hits(line)}, reverse=True)
        for a, b in spans:
            line = line[:a] + "[REDACTED]" + line[b:]
        out.append(line)
    return "\n".join(out)
