#!/usr/bin/env python3
"""
Meeting Notes Parser - Deterministic parsing script
Handles date extraction, standardization, and action item structuring.
"""

import sys
import json
import re
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional

from dateutil import parser as date_parser


# Simple business day calculator (skips weekends)
def add_business_days(start_date: datetime, days: int) -> datetime:
    current = start_date
    added = 0
    while added < days:
        current += timedelta(days=1)
        if current.weekday() < 5:  # 0-4 = Mon-Fri
            added += 1
    return current


def business_days_between(start_date: datetime, end_date: datetime) -> int:
    if end_date.date() <= start_date.date():
        return 0
    count = 0
    current = start_date
    while current.date() < end_date.date():
        current += timedelta(days=1)
        if current.weekday() < 5:
            count += 1
    return count


def next_weekday(base: datetime, weekday: int) -> datetime:
    days_ahead = (weekday - base.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return base + timedelta(days=days_ahead)


def resolve_date_phrase(phrase: str, base: datetime) -> Optional[datetime]:
    phrase_l = phrase.strip().lower()

    weekday_map = {
        "monday": 0,
        "tuesday": 1,
        "wednesday": 2,
        "thursday": 3,
        "friday": 4,
        "saturday": 5,
        "sunday": 6,
    }

    if phrase_l in {"tomorrow", "eod tomorrow", "eob tomorrow"}:
        return base + timedelta(days=1)
    if phrase_l in {"today", "eod", "eob", "end of day"}:
        return base
    if phrase_l in {"end of next week", "by end of next week"}:
        this_week_monday = base - timedelta(days=base.weekday())
        return this_week_monday + timedelta(days=11)  # next week's Friday

    m = re.match(r"(next|this)?\s*(monday|tuesday|wednesday|thursday|friday|saturday|sunday)$", phrase_l)
    if m:
        qualifier, day_name = m.groups()
        wd = weekday_map[day_name]
        target = next_weekday(base, wd)
        if qualifier == "next":
            target += timedelta(days=7)
        return target

    try:
        parsed = date_parser.parse(phrase, default=base, fuzzy=True)
        if parsed.year == base.year and re.fullmatch(r"\d{1,2}/\d{1,2}", phrase_l):
            if parsed.date() < base.date():
                parsed = parsed.replace(year=base.year + 1)
        return parsed
    except (ValueError, OverflowError):
        return None


def extract_date_phrase(text: str) -> Optional[str]:
    patterns = [
        r"\b(?:by\s+)?end of next week\b",
        r"\b(?:eod|eob)(?:\s+tomorrow)?\b",
        r"\b(?:next|this)?\s*(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
        r"\b\d{1,2}/\d{1,2}\b",
        r"\b(?:jan|january|feb|february|mar|march|apr|april|may|jun|june|jul|july|aug|august|sep|september|oct|october|nov|november|dec|december)\s+\d{1,2}\b",
        r"\btomorrow\b",
    ]
    for pattern in patterns:
        m = re.search(pattern, text, flags=re.IGNORECASE)
        if m:
            return m.group(0)
    return None


def extract_assignee(text: str) -> Optional[str]:
    m = re.match(r"^\s*([A-Z][a-z]+)\s*(?:,|:)?\s", text)
    return m.group(1) if m else None


def extract_task(text: str, date_phrase: Optional[str], assignee: Optional[str]) -> str:
    task = text
    if assignee:
        task = re.sub(rf"^\s*{re.escape(assignee)}\s*(?:,|:)?\s*", "", task, flags=re.IGNORECASE)
    if date_phrase:
        task = re.sub(re.escape(date_phrase), "", task, flags=re.IGNORECASE)
    task = re.sub(r"\b(by|before|due|please)\b", "", task, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", task).strip(" .,-")


def parse_meeting_notes(notes: str) -> Dict[str, Any]:
    now = datetime.now()
    chunks = [c.strip() for c in re.split(r"[.\n;]+", notes) if c.strip()]
    action_items: List[Dict[str, Any]] = []
    warnings: List[str] = []

    for chunk in chunks:
        phrase = extract_date_phrase(chunk)
        if not phrase:
            continue

        resolved = resolve_date_phrase(phrase, now)
        if not resolved:
            warnings.append(f"Could not confidently parse date phrase: '{phrase}'")
            continue

        assignee = extract_assignee(chunk)
        task = extract_task(chunk, phrase, assignee) or "Follow up on noted action"
        confidence = 0.75 if any(x in phrase.lower() for x in ["next", "eod", "end of"]) else 0.9

        action_items.append(
            {
                "task": task,
                "assignee": assignee,
                "original_date_phrase": phrase,
                "standardized_date": resolved.strftime("%Y-%m-%d"),
                "business_days_from_today": business_days_between(now, resolved),
                "confidence": round(confidence, 2),
            }
        )

    return {
        "action_items": action_items,
        "summary": (
            "Extracted action items with normalized deadlines."
            if action_items
            else "No actionable items with parseable dates were found."
        ),
        "warnings": warnings if warnings else ([] if action_items else ["No clear action items found."]),
    }


def main() -> None:
    if len(sys.argv) > 1:
        notes = sys.argv[1]
    else:
        notes = sys.stdin.read()

    result = parse_meeting_notes(notes)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
