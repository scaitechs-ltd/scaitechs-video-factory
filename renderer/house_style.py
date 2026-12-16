"""SCAITECHS on-screen house style (Flavio, 13 Dec 2026).
Database and server product names are always written in capitals on screen and in captions: DB2, ORACLE, SQL SERVER ...
Applied at render time to on-screen text and captions only; the narration SSML keeps normal case so the voice still says
"Oracle" as a word, not letter by letter."""
import re

CAPS = [
    (r"\bDb2\b", "DB2"),
    (r"\bOracle\b", "ORACLE"),
    (r"\bSQL Server\b", "SQL SERVER"),
    (r"\bPostgreSQL\b", "POSTGRESQL"),
    (r"\bMySQL\b", "MYSQL"),
    (r"\bMariaDB\b", "MARIADB"),
    (r"\bSnowflake\b", "SNOWFLAKE"),
]


def caps(text):
    if not isinstance(text, str):
        return text
    for rx, rep in CAPS:
        text = re.sub(rx, rep, text)
    return text


def apply(obj):
    """Return a copy of a JSON-like structure with every string passed through caps(); keys left alone."""
    if isinstance(obj, str):
        return caps(obj)
    if isinstance(obj, list):
        return [apply(x) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in ("id", "file", "image", "script", "src", "path") else apply(v)) for k, v in obj.items()}
    return obj
