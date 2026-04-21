"""
Schema validation utilities
"""

import sqlite3
from typing import Tuple, Optional


def validate_schema(sql: str) -> Tuple[bool, Optional[str]]:
    """
    Validate SQL schema by attempting to execute it in SQLite

    Args:
        sql: SQL schema string

    Returns:
        Tuple of (is_valid, error_message)
    """
    try:
        conn = sqlite3.connect(":memory:")
        cur = conn.cursor()
        cur.executescript(sql)
        conn.close()
        return True, None
    except Exception as e:
        return False, str(e)


def parse_sql_statements(sql: str) -> list[str]:
    """
    Parse SQL string into individual statements

    Args:
        sql: SQL string

    Returns:
        List of SQL statements
    """
    statements = []
    current = ""
    for line in sql.split("\n"):
        line = line.strip()
        if not line or line.startswith("--"):
            continue
        current += line + " "
        if line.endswith(";"):
            statements.append(current.strip())
            current = ""
    if current.strip():
        statements.append(current.strip())
    return statements
