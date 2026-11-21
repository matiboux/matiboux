#!/usr/bin/env python3
"""Update the age in the profile README from a birth date."""

import datetime as dt
import os
from pathlib import Path
import re
from zoneinfo import ZoneInfo


def main() -> None:
    birth_date = dt.date.fromisoformat(os.environ["BIRTH_DATE"])
    today = dt.datetime.now(ZoneInfo("Europe/Paris")).date()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    if age < 0:
        raise ValueError("Birth date cannot be in the future")

    readme = Path("README.md")
    content = readme.read_text(encoding="utf-8")
    updated, count = re.subn(
        r"(?<=I'm Mati, )\d+(?= years old)", str(age), content
    )
    if count != 1:
        raise ValueError(f"Expected exactly one profile age, found {count}")
    if updated != content:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
