# meeting-notes-parser

Parses raw meeting notes into structured action items with normalized dates and confidence signals.

## Todo List (in order)

### Step 1: Create repository and skill folder

- Create a new GitHub repo (recommended: `hw5-meeting-notes-parser`)
- Clone it locally
- Create the folder structure (`meeting-notes-parser/`)
- Put `SKILL.md` and `scripts/main.py` into that folder

### Step 2: Improve Python script

- Enhance `scripts/main.py` (recommended: add `python-dateutil` for stronger date parsing)
- Test the script in terminal:

```bash
cd meeting-notes-parser
python scripts/main.py "Team meeting tomorrow. Sarah finish report by next Friday."
```

### Step 3: Test the skill in an assistant

- Open Claude Code / Cursor / your AI assistant
- Provide the full `meeting-notes-parser` folder
- Test at least 3 prompts:
  - Normal case (clear notes)
  - Edge case (ambiguous date)
  - Caution case (almost no action items)

### Step 4: Write README

- Explain the skill purpose
- Explain why the script is needed
- Show demo behavior
- Document limitations
- Add video link (after Step 5 is completed)
