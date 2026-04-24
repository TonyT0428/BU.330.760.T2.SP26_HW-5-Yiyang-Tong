# SKILL: meeting-notes-parser

**Name**: meeting-notes-parser  
**Version**: 1.0  
**Description**:  
Parses raw meeting notes to extract structured action items with standardized dates, assignees, and tasks. Handles messy natural language dates (e.g. "next Friday", "EOD", "by end of next week", "3/15") and converts them into reliable ISO dates and business days.

## When to Use This Skill

- Use when user pastes meeting notes and wants reliable, structured action items with correct dates.
- Especially useful when notes contain ambiguous dates, multiple time references, or need business-day calculations.

## When NOT to Use This Skill

- Do not use for general meeting summarization without action items.
- Do not use if the notes are extremely short or contain no tasks/dates.

## Expected Inputs

- Raw meeting notes as a string (can be long and messy).

## Expected Output Format

```json
{
  "action_items": [
    {
      "task": "string",
      "assignee": "string or null",
      "original_date_phrase": "string",
      "standardized_date": "YYYY-MM-DD",
      "business_days_from_today": integer,
      "confidence": float
    }
  ],
  "summary": "short summary of key decisions and open items",
  "warnings": ["any date conflicts or unclear items"]
}
```

## Step-by-Step Instructions for the Agent

1. Receive raw meeting notes.
2. Call the `meeting_notes_parser` script with the full notes.
3. Use the returned structured JSON to generate a friendly final response.
4. Always show the user both the structured data and natural language summary.

## Important Limitations

- Date parsing works best for English notes (can be extended later).
- Very ambiguous dates may have lower confidence scores.
- Does not send emails or create calendar events; only parses and structures.

## Examples of Good Use

- Input: "Alex, please finish the report by next Friday. Team meeting EOD tomorrow."
- Output: Clean JSON with dates converted to actual calendar dates.
