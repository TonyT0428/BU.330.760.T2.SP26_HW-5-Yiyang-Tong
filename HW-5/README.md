# HW5: Reusable AI Skill - Meeting Notes Parser

## Skill Overview
This skill parses raw meeting notes into structured action items with reliable, standardized dates and business-day calculations.

## Why a Script is Necessary
LLMs are unreliable at parsing dates ("next Friday", "EOD", "end of next week", business days, etc.). The Python script handles all deterministic logic (date parsing, standardization, JSON structuring), while the LLM focuses on understanding context and generating user-friendly output.

## Folder Structure
```text
meeting-notes-parser/
├── SKILL.md
├── scripts/
│   └── main.py
├── README.md
```

## How to Use the Skill
1. Give the entire `meeting-notes-parser` folder to any coding assistant.
2. Use prompts such as: "Use the meeting-notes-parser skill to process these notes: ..."

## Test Results
- Normal case: Successfully extracts action items with correct dates.
- Edge case: Handles vague dates and returns confidence scores.
- Cautious case: Detects low action-item density and adds warnings.

## Limitations
- Best with English meeting notes.
- Date parsing can be improved with more advanced libraries.
- Only parses — does not create calendar events or send emails.

## Walkthrough Video
[Watch the Demo Video](https://youtu.be/_FmsMEeaYno)

## Reflection
I learned the importance of separating deterministic code (date logic) from LLM reasoning. This makes the skill much more reliable and truly reusable.
