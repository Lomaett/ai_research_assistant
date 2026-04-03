# AI Research Assistant

## Overview
The AI Research Assistant is a modular application designed to streamline research workflows. It integrates multiple AI agents to perform tasks such as planning, searching, writing, and email communication. The application is orchestrated to ensure seamless collaboration between these agents, enabling efficient and effective research processes.

## Features
- **Planner Agent**: Creates detailed research plans and timelines.
- **Search Agent**: Conducts web searches and gathers relevant information.
- **Writer Agent**: Assists in drafting and editing research documents.
- **Email Agent**: Manages email communication for research collaboration.
- **Research Orchestrator**: Coordinates the agents to work together effectively.

## Project Structure
```
ai_research_assistant/
├── ai_agents/
│   ├── __init__.py
│   ├── email_agent.py
│   ├── planner_agent.py
│   ├── search_agent.py
│   └── writer_agent.py
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── research_orchestrator.py
├── configs/
│   └── model_config.yml
├── reports/
│   └── report.md
├── pyproject.toml
└── README.md
```

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai_research_assistant
   ```
2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage
Run the main application:
```bash
uv run -m app.main
```

## Configuration
- Modify `configs/model_config.yml` to adjust model parameters and settings.

## Contributing
Contributions are welcome! Please follow these steps:
1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Submit a pull request with a detailed description of your changes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contact
For questions or support, please contact the project maintainer at [ajirioguh@gmail.com](mailto:ajirioguh@gmail.com).