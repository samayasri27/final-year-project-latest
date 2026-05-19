# Nexus AI Systems 🐈

Nexus is a state-of-the-art multi-agent specialized workforce architecture designed for complex, departmentalized task orchestration. It operates as a coordinated virtual company with independent agent experts sharing a unified memory layer.

## Project Structure

The system is organized into specialized departments, each housing agents with focused expertise:

### 🏢 Executive Department (`./executive/`)
*   **CEO (`ceo.py`)**: Strategic lead and overall company orchestrator.
*   **COO (`coo.py`)**: Operations lead, focused on workflow efficiency and resource management.
*   **CFO (`cfo.py`)**: Financial and legal risk assessor, ensuring compliance and budget alignment.

### 📢 Marketing Department (`./marketing/`)
*   **CMO (`cmo.py`)**: Brand positioning and market strategy lead.
*   **Content Strategist (`content_strategist.py`)**: Narrative and copy expert.
*   **Social Media Manager (`social_media_manager.py`)**: Multi-platform engagement specialist.

### 🛠️ Engineering Department (`./engineering/`)
*   **CTO (`cto.py`)**: Technical vision, architectural oversight, and stack selection.
*   **Frontend Engineer (`frontend_engineer.py`)**: UI/UX and responsive implementation specialist.
*   **Backend Engineer (`backend_engineer.py`)**: Server-side logic, API design, and data integrity expert.
*   **DevOps Engineer (`devops_engineer.py`)**: Infrastructure, automation, and deployment lead.

### 📦 Product Department (`./product/`)
*   **Product Manager (`product_manager.py`)**: Roadmap lead and requirement translator.
*   **QA Engineer (`qa_engineer.py`)**: Quality assurance, testing, and debugging expert.

## Core Features

### 🧠 Shared Memory Layer
Nexus implements a sophisticated **Shared Memory Layer** accessible by all agents across all departments.
*   **SQL Layer**: Persistent storage for structured data, global facts, and historical context using SQLite.
*   **Vector Layer**: High-performance semantic search support (ChromaDB architecture) for context-aware retrieval.
*   **Real-time Synchronization**: Every action and discovery made by an agent is instantaneously synced to the shared memory, ensuring a unified corporate consciousness.

### 💓 Heartbeat Service (`heartbeat.py`)
A background service that maintains agent health, system connectivity, and ensures smooth operational flow.

## Getting Started

1.  **Configure Environment**: Set up your LLM credentials and workspace variables in the `internal/` configuration.
2.  **View Hierarchy**: Run `python3 agents.py` to see the full corporate structure and available roles.
3.  **Start the CEO**: Initialize the system by running the master orchestrator:
    ```bash
    python3 executive/ceo.py
    ```
4.  **Delegate**: Use the CEO or specialized leads to spawn background tasks to specific departments.

---
*Created by Nexus AI Systems.*
