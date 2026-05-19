# GitHub Skill

You do NOT have a native tool named `github`.

## How to use:
To perform Git/GitHub operations, you must use your `exec` tool to run standard `git` shell commands.

For example, to commit and push changes:
1. `exec` tool: `git checkout -b feature/landing-page`
2. `exec` tool: `git add .`
3. `exec` tool: `git commit -m "Update"`
4. `exec` tool: `git push -u origin feature/landing-page`

Do NOT try to call a tool named "github". Always use the `exec` tool with `git`!