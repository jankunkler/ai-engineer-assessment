# Technical Requirements

## Overview

Build a complete research system consisting of two integrated components:

1. **Research Tool Service** - MCP-compliant service that exposes research tools
2. **Research Agent** - LLM-powered agent that orchestrates tool usage to fulfill research requests

The agent receives natural language research requests, decides which tools to use, and synthesizes comprehensive responses.

## Core Requirements

### 1. Research Tool Service Implementation

Your tool service must implement MCP (Model Context Protocol) with these HTTP endpoints:

#### `GET /mcp/spec`
- Returns MCP specification describing available tools
- Must include tool specifications with parameters and descriptions
- Should follow MCP protocol standards

#### `POST /mcp/run/{tool_name}`
- Executes the specified tool with given parameters
- Accepts a `ToolRequest` body with tool parameters
- Returns a `ToolResponse` with results or error information

#### `GET /`
- Health check endpoint
- Returns basic service status

### 2. Research Agent Implementation

Your agent must implement these endpoints:

#### `POST /research`
- Accepts natural language research requests
- Uses reasoning to determine appropriate tool sequence
- Calls tool service via MCP to gather information
- Synthesizes comprehensive research reports
- Returns structured final response

#### `GET /`
- Health check endpoint
- Returns agent status

### 3. Required Tools (for Tool Service)

Implement at least these two tools:

#### Tool: `search`
- **Purpose**: Search for information on a given topic using mock data sources
- **Parameters**:
  - `query` (string, required): The search query
  - `sources` (list, optional): Preferred source types
  - `max_results` (integer, optional): Maximum results to return
- **Returns**: List of `ResearchResult` objects

#### Tool: `synthesize`
- **Purpose**: Synthesize multiple research results into a coherent summary
- **Parameters**:
  - `results` (list, required): List of research results to synthesize
  - `focus` (string, optional): Specific focus or angle for synthesis
- **Returns**: `ResearchSynthesis` object with summary and insights

#### Tool: `analyze` (Optional)
- **Purpose**: Analyze research results for specific patterns or insights
- **Parameters**:
  - `results` (list, required): Research results to analyze
  - `analysis_type` (string, optional): Type of analysis to perform
- **Returns**: Analysis results with confidence scores

### 4. Agent Reasoning Requirements

Your agent must demonstrate intelligent tool orchestration:

- **Query Understanding**: Parse natural language research requests
- **Tool Selection**: Decide which tools to use and in what sequence
- **Parameter Generation**: Generate appropriate parameters for tool calls
- **Result Integration**: Combine results from multiple tool calls
- **Response Synthesis**: Create comprehensive final research reports

### 5. AI/ML Integration Requirements

- **Choose your approach**: Use any AI/ML library or API (OpenAI, Anthropic, local models, etc.)
- **Intelligent processing**: Don't just return raw search results - add intelligence through:
  - Content summarization
  - Relevance scoring
  - Key insight extraction
  - Source credibility assessment
- **Error handling**: Graceful handling of AI API failures or rate limits

### 6. Data Sources

**Use the provided mock data sources** - you don't need to integrate with real APIs for this assessment.

The assessment includes comprehensive mock data covering:
- **Technology topics** (renewable energy, quantum computing, AI)
- **Business topics** (remote work, productivity trends)
- **Scientific topics** (sustainable agriculture, mental health)
- **Multiple source types** (academic papers, news articles, industry reports)

You can extend the mock data if needed, but the provided sources are sufficient for a complete implementation.

### 7. Code Quality Requirements

#### Error Handling
- Proper HTTP status codes
- Structured error responses
- Logging of errors and key operations
- Graceful degradation when external services fail

#### Data Validation
- Use Pydantic models for request/response validation
- Validate tool parameters
- Handle malformed inputs appropriately

#### Code Structure
- Clean, readable code with proper separation of concerns
- Use of appropriate design patterns
- Modular architecture that's easy to extend

#### Configuration
- Environment-based configuration (API keys, endpoints, etc.)
- No hardcoded secrets or configuration

### 6. Testing Considerations

While you don't need comprehensive tests in 3 hours, your code should be:
- **Testable**: Clear interfaces and dependency injection where appropriate
- **Documented**: Key functions should have docstrings
- **Demonstrable**: Include examples of how to test your endpoints

## Technical Constraints

### Time Limit
- **3 hours total** - manage your time effectively
- Focus on core functionality first, then add polish

### Dependencies
- **Python 3.12+**
- **FastAPI** for the web framework
- **Use provided common models** - don't reinvent the data structures
- **Your choice** of AI/ML libraries
- **FastMCP** (optional) - Python framework for building MCP-compliant services
- **BAML-py** (optional) - Framework for structured LLM prompting and interaction

### Optional Enhancements

If you have extra time, consider:
- Docker containerization
- Async/await for better performance
- Caching frequently requested research
- Rate limiting for external API calls
- More sophisticated prompt engineering
- Additional research sources

## Success Criteria

Your implementation will be evaluated on:

1. **Functional completeness** - Does it meet the core requirements?
2. **Code quality** - Is it clean, well-structured, and maintainable?
3. **AI integration** - How effectively do you use AI to add value?
4. **Error handling** - How robust is your implementation?
5. **API design** - Do your endpoints follow good practices?
6. **Documentation** - Are your design decisions clear?

## Getting Started Tips

1. **Plan first** - Spend 15-30 minutes planning your approach
2. **Start simple** - Get basic endpoints working before adding complexity
3. **Test as you go** - Use curl or Python requests to test your endpoints
4. **Document assumptions** - If you make implementation choices, document why
5. **Time management** - Don't get stuck on one piece for too long

## Example Usage

Once implemented, your system should support interactions like:

```bash
# Get tool specifications from research tools service
curl http://localhost:8001/mcp/spec

# Call tools directly (for testing the tool service)
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{"params": {"query": "renewable energy storage", "max_results": 3}}'

# Research via agent (main user interface)
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"request": "Please research the latest trends in sustainable agriculture and their impact on food security"}'
```

## Architecture Overview

```
User Request
     ↓
[Research Agent] ← Reasoning & Tool Orchestration (Port 8000)
     ↓ (MCP calls)
[Research Tools Service] ← search, synthesize, analyze tools (Port 8001)
     ↓
Mock Data Sources
```