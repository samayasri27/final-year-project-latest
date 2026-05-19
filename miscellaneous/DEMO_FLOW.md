# Nexus AI: Corporate Automation Demo Flow

This document outlines the end-to-end autonomous workflow for the Nexus AI agent. We will use this file to refine and perfect the sequence of actions.

## Current Autonomous Flow

1.  **Phase 1: Project Intake (Jira)**
    *   **Action**: `mcp_jira_create_issue`
    *   **Trigger**: User makes a request (e.g., "Build a landing page for a new fintech app").
    *   **Result**: A new ticket is created in Jira with the requirements, title, and priority.

2.  **Phase 2: Strategic Delegation (CEO Agent)**
    *   **Action**: The CEO agent analyzes the Jira ticket and delegates tasks to the appropriate team members.
    *   **Delegates**: Primarily to the **Frontend Engineer**.

3.  **Phase 3: Visual Design & UI Generation (Stitch MCP)**
    *   **Action**: `mcp_stitch_generate_screen_from_text`
    *   **Detail**: The Frontend Engineer calls the **Official Google Stitch MCP**.
    *   **Result**: Real UI designs are generated on Google's servers. The agent retrieves the `projectId` and `sessionId`.
    *   **Extraction**: `mcp_stitch_get_screen` is used to pull the generated HTML/CSS code.

4.  **Phase 4: Code Implementation & Deployment (GitHub)**
    *   **Action**: `github_push_code` (via the GitHub Skill).
    *   **Detail**: The agent takes the code from Stitch, refines it if necessary, and pushes it to a new branch or repository.
    *   **Result**: Code is live on GitHub.

5.  **Phase 5: Automated Deployment (Vercel)**
    *   **Action**: `vercel deploy` (via DevOps Manager)
    *   **Detail**: The DevOps Manager agent connects the GitHub repository to Vercel and triggers a production deployment.
    *   **Result**: A live, public URL for the website (e.g., `nexus-ai-fintech.vercel.app`).

6.  **Phase 6: Stakeholder Notification (Telegram)**
    *   **Action**: `send_telegram_message`
    *   **Detail**: Once the site is live, the agent sends a final notification.
    *   **Content**: "Mission Accomplished! 🚀\n\nDesign: Stitch AI\nCode: GitHub\nLive: [Vercel URL]\n\nJira Ticket #123 closed."

---

## Proposed Changes / Discussion
*User: Please add your thoughts or changes below this line.*

- [x] Added Vercel Deployment Phase.
- [x] Updated Telegram to include live URL.

so after phase 4 it can just notigy about the process via telegram it is fine, but also, after phase 4 it shd deploy tht repo or tht website via vercel, then give me tht deployed url ok
then for now this only at the end it can update in the telegram with the link like this ok
