<!-- 
    CRITICAL CONTEXT FOR FUTURE AI SESSIONS: 
    This file is the "Single Source of Truth" and "Persistent memory" for the Nexus AI project.
    If the chat history is lost, use this file to understand the current architecture, 
    business goals, and pending tasks. Maintain this file in EVERY session.And Update it everytime you make changes.
-->

# Project History: Nexus AI Corporate Agents

## Project Overview
Nexus is a multi-agent specialized workforce architecture designed for complex, departmentalized task orchestration. It operates as a coordinated virtual company with independent agent experts sharing a unified memory layer (SQL and Vector).

## Current Status (as of 2026-04-16)
- **Demo Strategy Active**: Agents are instructed to prioritize returning Branch/Deployment URLs (Vercel/GitHub) for the final project demo to judges.
- **Repository Connected**: Central repository set to `samayasri27/final_year_project_nexus_agent`.
- **Automated Alerts Active**: CEO periodically sends status updates ("what is the updates") via Gmail and Telegram.
- **Safety Guardrails Active**: Mandatory user approval for all other external actions (Twitter, Vercel, etc.).
- **Groq Load Balancing**: Multi-key rotation (5x keys) is active for Llama models.
- **Helper Department**: "Internal Tools" department is active.

## Recent Actions
- **Notification Upgrade**: Implemented the `gmail` skill and updated the `telegram` skill to allow proactive status reporting without user approval.
- **CEO Logic Upgrade**: Updated the CEO role to handle periodic "what is the updates" tasks via Gmail/Telegram.
- **Safety Upgrade**: Injected "MANDATORY USER APPROVAL" for external skill executions, except for owner alerts.
- **Infrastructure Upgrade**: Built a custom Groq provider balancer in `nexus.py`.

## Outstanding Tasks/Next Steps
- [ ] Complete the `COMPANY_PROFILE.md` with specific business details.
- [ ] Implement actual logic for specialized agents (currently mostly boilerplate).
- [ ] Verify connectivity between agents and the shared memory layer.
- [ ] (Pending User Confirmation): Integrate with the `email-craft-studio` or other external systems if required.

---
*This file is maintained by the AI assistant to provide context and history for future sessions.*
