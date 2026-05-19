import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "internal"))

from nexus.agent.company import list_departments

def show_company_structure():
    print("="*40)
    print("NEXUS AI SYSTEMS - CORPORATE HIERARCHY")
    print("="*40)
    print("\n[+] EXECUTIVE DEPARTMENT (./executive/)")
    print("    - CEO, COO, CFO")
    print("\n[+] MARKETING DEPARTMENT (./marketing/)")
    print("    - CMO, Content Strategist, Social Media Manager")
    print("\n[+] ENGINEERING DEPARTMENT (./engineering/)")
    print("    - CTO, Frontend, Backend, DevOps")
    print("\n[+] PRODUCT DEPARTMENT (./product/)")
    print("    - Product Manager, QA Engineer")
    print("\n" + "="*40)
    print("All memory is synchronized across departments via Shared Memory Layer.")

if __name__ == "__main__":
    show_company_structure()
