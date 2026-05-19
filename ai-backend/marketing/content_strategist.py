import sys, os, asyncio
from pathlib import Path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'internal'))
from nexus.agent.company import get_role

def get_profile():
    return get_role('content_strategist')

if __name__ == '__main__':
    profile = get_profile()
    if profile:
        print(f'--- {profile.name} ---')
        print(f'Objective: {profile.description}')
        if profile.skills:
            print(f'Capabilities: {", ".join(profile.skills)}')
        print(f'Status: Ready to receive tasks via CEO.')
