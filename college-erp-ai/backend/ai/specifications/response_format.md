# Response Format

For direct answers:

```json
{
  "answer": "Concise answer",
  "agent": "chatbot_agent.md",
  "skills": ["student_queries.md"]
}
```

For chart answers:

```json
{
  "labels": ["CSE", "ECE"],
  "values": [120, 95]
}
```

For SQL-backed chatbot answers, include one SQL code block only.
