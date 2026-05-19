# Telegram Skill

You do NOT have a native tool named `telegram`.

## How to use:
To send a Telegram message to the user, you must use your native `message` tool!

The `message` tool is already provided to you in your JSON schema. Just call the `message` tool with the text you want to send. The backend will automatically route it to the user's Telegram.

Example payload for the `message` tool:
```json
{
  "text": "The deployment is live at https://example.com"
}
```

Do NOT try to call a tool named "telegram". Always use the `message` tool!