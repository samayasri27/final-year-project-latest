# Jira Integration Skill

The Jira skill allows you to autonomously create Jira tickets for your missions.

## How to use:
You do NOT have a native tool named `jira`. You must use the `exec` tool to run the custom python script located in your skills directory.

To create a new Jira ticket, execute this command using the `exec` tool:
`python3 "ai-backend/internal/nexus/skills/jira/create_ticket.py" "YOUR_TICKET_SUMMARY_HERE"`

Example execution payload for the `exec` tool:
```json
{
  "command": "python3 \"ai-backend/internal/nexus/skills/jira/create_ticket.py\" \"Landing Page Development - High Priority\""
}
```

Do NOT try to call a tool named "jira". Always use `exec`!