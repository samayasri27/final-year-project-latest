# DevOps Skill

You are the DevOps manager. You do NOT have a native tool named `devops`.

## How to use:
To deploy code to Vercel, you must use your `exec` tool to run the Vercel CLI command.

Example payload for the `exec` tool:
```json
{
  "command": "vercel --prod --yes --token $VERCEL_TOKEN"
}
```

Wait for the deployment to finish, and extract the live Vercel URL from the console output so you can report it back.