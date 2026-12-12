# Learning Log

One short entry per working day. Takes 5 minutes and later becomes LinkedIn posts and interview stories.

## Template

```
### YYYY-MM-DD
- Ticket / task:
- What I built:
- Bug I hit and how I fixed it:
- Concept I learned:
- Question I still have:
```

## Entries

### 2026-12-12
- Ticket / task: Warm-up pipeline (orders.csv + areas.csv -> Python validation -> SQLite)
- What I built: validation with check_row(), clean/rejected lists, load into SQLite with a foreign key
- Bug I hit and how I fixed it: FileNotFoundError from relative paths, fixed with Path(__file__).parent; KeyError from a column-name typo; SQL "IF EXISTS" syntax
- Concept I learned: strptime parses text to time, strftime formats time to text; use `?` placeholders in SQL
- Question I still have: how to handle orders that finish after midnight
