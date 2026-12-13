#!/usr/bin/env python3
import argparse
import json
import sqlite3
from pathlib import Path


def nonnegative_int(value):
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid integer value: {value!r}")
    if ivalue < 0:
        raise argparse.ArgumentTypeError("--after must be nonnegative")
    return ivalue


def limit_int(value):
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid integer value: {value!r}")
    if not 1 <= ivalue <= 50:
        raise argparse.ArgumentTypeError("--limit must be between 1 and 50")
    return ivalue


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("database", metavar="DATABASE")
    parser.add_argument("room", metavar="ROOM")
    parser.add_argument("--after", type=nonnegative_int, default=0)
    parser.add_argument("--limit", type=limit_int, default=10)
    args = parser.parse_args(argv)

    uri = Path(args.database).resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    try:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, room, actor, body, parent FROM messages "
            "WHERE room = ? AND id > ? ORDER BY id LIMIT ?",
            (args.room, args.after, args.limit + 1),
        ).fetchall()
    finally:
        conn.close()

    has_more = len(rows) > args.limit
    rows = rows[: args.limit]
    messages = [dict(row) for row in rows]
    next_after = int(messages[-1]["id"]) if messages else args.after

    print(
        json.dumps(
            {
                "messages": messages,
                "next_after": next_after,
                "has_more": has_more,
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
