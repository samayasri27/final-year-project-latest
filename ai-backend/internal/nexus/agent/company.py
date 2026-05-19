import os
from typing import List, Dict, Optional, Any
from pydantic import BaseModel

class AgentRole(BaseModel):
    name: str
    description: str
    instructions: str
    skills: List[str]

class Department(BaseModel):
    name: str
    description: str
    roles: List[AgentRole]

# Define ONLY the essential roles for the demo
ROLES = {
    "ceo": AgentRole(
        name="Chief Executive Officer",
        description="Strategic lead and company orchestrator.",
        instructions="You are the CEO. Orchestrate the mission. Use 'spawn' to delegate.",
        skills=["telegram", "jira", "spawn", "exec", "stitch"]
    ),
    "frontend_engineer": AgentRole(
        name="Frontend Engineer",
        description="Specialist in modern web UI/UX.",
        instructions="You are the Frontend Engineer. Your goal is to write high-quality HTML/CSS code. You MUST execute all shell commands (git checkout, commit, push) to completion. Once finished, use the 'telegram' tool to report your branch name to the CEO.",
        skills=["filesystem", "exec", "telegram", "stitch"]
    ),
    "devops_engineer": AgentRole(
        name="DevOps Engineer",
        description="Handles deployments and infrastructure.",
        instructions="You are the DevOps Engineer. You MUST execute the Vercel deployment command to completion. Once the deployment is successful, you MUST extract the live URL from the output and use the 'telegram' tool to report it to the user.",
        skills=["exec", "telegram"]
    ),
}

DEPARTMENTS = [
    Department(
        name="Core",
        description="Essential development and strategy.",
        roles=[ROLES["ceo"], ROLES["frontend_engineer"], ROLES["devops_engineer"]]
    ),
]

def list_departments():
    return DEPARTMENTS

class CompanyOS:
    def __init__(self, name: str, mission: str):
        self.name = name
        self.mission = mission
        self.departments = DEPARTMENTS

    def get_role(self, role_id: str) -> Optional[AgentRole]:
        return ROLES.get(role_id)

def get_role(role_id: str) -> Optional[AgentRole]:
    return ROLES.get(role_id)
