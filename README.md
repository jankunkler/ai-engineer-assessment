# AI Engineer Assessment - Research Agent Implementation

## Overview

Welcome to our AI Engineer assessment! You'll be building a research agent microservice that integrates with a distributed AI system architecture. This assessment is designed to evaluate your ability to work with modern AI/ML tools, microservices architecture, and production-ready code practices.

**Time Allocation: 3 hours**

## Background Context

You're joining a team building an intelligent AI system that helps users with complex research tasks. The system follows a microservices architecture where:

- **Agents** are LLM-powered entities that use reasoning and available tools to solve problems
- **Tools** are specific functions exposed via MCP (Model Context Protocol) that agents can call
- **Tool Services** are microservices that host tools and make them available to agents via MCP

Your task is to implement both components: a research tool service that exposes research capabilities via MCP, and an intelligent agent that can take high-level research requests and orchestrate tool calls to fulfill them.

## What You'll Build

You'll build two integrated components:

**1. Research Tool Service** - A FastAPI-based service that:
- Implements MCP (Model Context Protocol) to expose research tools
- Provides tools like `search`, `synthesize`, and `analyze`
- Uses mock data sources (no need to integrate real APIs)
- Returns structured, intelligent responses

**2. Research Agent** - An LLM-powered agent that:
- Accepts natural language research requests from users
- Decides which tools to use and how to sequence them
- Calls the tool service via MCP to gather information
- Synthesizes final comprehensive research reports
- Demonstrates reasoning and tool orchestration capabilities

## Assessment Structure

```
├── README.md                    # This file
├── REQUIREMENTS.md             # Detailed technical requirements
├── starter_code/               # Starter code and templates
│   ├── services/
│   │   ├── research_tools/     # MCP-compliant tool service (Port 8001)
│   │   └── research_agent/     # LLM-powered orchestrator agent (Port 8000)
│   ├── libs/
│   │   └── common/             # Shared models and utilities
│   └── docker-compose.yml      # Multi-service setup
├── data/                       # Mock data sources for research
└── evaluation/                 # Evaluation criteria and submission guide
```

## Getting Started

1. Read through all documentation files first
2. Review the starter code structure
3. Implement the research agent following the requirements
4. Test your implementation thoroughly
5. Document your approach and any assumptions

## Key Technologies

- **Python 3.12+**
- **FastAPI** for API framework
- **Pydantic** for data validation
- **Your choice of AI/ML libraries** (OpenAI, Anthropic, local models, etc.)
- **FastMCP** (optional but recommended for MCP implementation)
- **BAML-py** (optional framework for LLM prompting and interaction)
- **Docker** (optional but recommended)

## What We're Looking For

- **Clean, maintainable code** with proper structure
- **Production-ready practices** (error handling, logging, validation)
- **AI/ML engineering skills** (prompt engineering, response processing)
- **API design** following RESTful principles
- **Testing approach** and code reliability
- **Documentation** and clear communication of design decisions

## Time Management Suggestions

- **30 min**: Review requirements and plan your approach
- **2 hours**: Core implementation
- **30 min**: Testing, documentation, and final polish

## Submission

When complete, ensure your code is well-organized and documented. Be prepared to discuss:
- Your architectural decisions
- How you would scale this solution
- Any trade-offs you made given the time constraint
- How you would test this in production

Good luck! We're excited to see your approach to building intelligent AI systems.