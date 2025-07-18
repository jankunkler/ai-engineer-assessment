# Submission Guide

## What to Submit

Your completed research system implementation should include both components:

### Required Files
- **Research Tools Service** in `starter_code/services/research_tools/`
  - MCP-compliant tool service implementation
  - Updated requirements.txt with dependencies
- **Research Agent** in `starter_code/services/research_agent/`
  - LLM-powered agent that orchestrates tool calls
  - Updated requirements.txt with dependencies
- **Any additional modules** you created
- **Configuration files** for both services (if any)
- **Documentation updates** explaining your approach to both components

### Optional but Recommended
- **Docker files** if you modified them
- **Test scripts** or examples showing how to use your service
- **Performance notes** if you made optimizations
- **Known limitations** or areas for future improvement

## Code Organization

Ensure your code follows this dual-service structure:
```
starter_code/services/research_tools/
├── main.py                 # MCP tool service (Port 8001)
├── requirements.txt        # Tool service dependencies
├── config.py              # Configuration management (if needed)
├── tools/                 # Tool implementation modules (if separated)
├── utils/                 # Utility functions (if needed)
└── Dockerfile            # Updated if modified

starter_code/services/research_agent/
├── main.py                 # Agent orchestrator (Port 8000)
├── requirements.txt        # Agent dependencies
├── config.py              # Configuration management (if needed)
├── agent/                 # Agent logic modules (if separated)
├── utils/                 # Utility functions (if needed)
└── Dockerfile            # Updated if modified
```

## Documentation Requirements

### 1. Code Comments
- Document complex algorithms or business logic
- Explain any non-obvious design decisions
- Include docstrings for key functions and classes

### 2. README Updates (Optional)
If you make significant architectural decisions, create a brief `IMPLEMENTATION.md` explaining:
- Your approach to research and synthesis
- AI/ML integration choices
- Any trade-offs made due to time constraints
- How you would extend the solution with more time

### 3. Configuration Documentation
If your solution requires API keys or configuration:
- Document environment variables needed
- Provide example configuration files
- Explain how to set up external services

## Testing Your Submission

Before submitting, verify your implementation works:

### 1. Service Startup
```bash
# Start research tools service (MCP implementation)
cd starter_code/services/research_tools
pip install -r requirements.txt
python main.py  # Should start on port 8001

# Start research agent (orchestrator) 
cd starter_code/services/research_agent
pip install -r requirements.txt
python main.py  # Should start on port 8000
```
Both services should start without errors.

### 2. Basic Endpoints
Test both services work:
```bash
# Test research tools service (MCP)
curl http://localhost:8001/
curl http://localhost:8001/mcp/spec
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{"params": {"query": "test topic"}}'

# Test research agent (orchestrator)
curl http://localhost:8000/
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"request": "research renewable energy trends"}'
```

### 3. Error Handling
Verify both services handle errors gracefully:
```bash
# Test tools service error handling
curl -X POST http://localhost:8001/mcp/run/invalid
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{"params": {}}'

# Test agent error handling
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"request": ""}'
```

## Pre-Submission Checklist

### Research Tools Service (Port 8001)
- [ ] Service starts without errors
- [ ] MCP endpoints implemented (`/mcp/spec`, `/mcp/run/{tool_name}`)
- [ ] Search tool returns relevant results from mock data
- [ ] Synthesize tool processes multiple inputs intelligently
- [ ] Error handling works for invalid tools/parameters

### Research Agent (Port 8000)
- [ ] Agent starts without errors
- [ ] Research endpoint accepts natural language requests
- [ ] Agent demonstrates intelligent tool selection
- [ ] Agent successfully calls tools service via MCP
- [ ] Agent synthesizes comprehensive research reports
- [ ] Error handling works for invalid requests

### Both Services
- [ ] Code is clean and well-organized
- [ ] No hardcoded secrets or credentials
- [ ] Requirements.txt updated with dependencies
- [ ] AI/ML integration is working
- [ ] Services communicate properly via MCP

## Common Issues to Avoid

### Technical Issues
- **Import errors** - Ensure all dependencies are in requirements.txt
- **Port conflicts** - Use ports 8000 (agent) and 8001 (tools) as specified
- **Model import issues** - Use the provided common models correctly
- **API key errors** - Handle missing API keys gracefully

### Code Quality Issues
- **Hardcoded values** - Use configuration for API keys and endpoints
- **No error handling** - Every external API call should handle failures
- **Inconsistent responses** - Follow the ToolResponse model format
- **Poor separation of concerns** - Keep AI logic separate from API routing

## Evaluation Process

Your submission will be evaluated through:

1. **Automated testing** - Basic functionality and endpoint availability
2. **Manual testing** - Research quality and edge case handling
3. **Code review** - Architecture, quality, and best practices
4. **Discussion** - Explanation of design decisions and trade-offs

## Questions During Evaluation

Be prepared to discuss:
- **Architecture decisions** - Why you structured the code as you did
- **AI integration approach** - How you chose to integrate AI/ML services
- **Trade-offs made** - What you prioritized given the time constraint
- **Scaling considerations** - How you would improve the solution
- **Testing strategy** - How you would test this in production
- **Error scenarios** - How your solution handles various failure modes

## Time Management Tips

If you're running short on time:
- **Focus on core functionality** first - Get basic research working
- **Use mock data** if external APIs are problematic
- **Add error handling** to critical paths only
- **Document incomplete areas** so we understand your approach
- **Prioritize working code** over perfect code

## Getting Help

If you encounter blocking technical issues:
- Check that all imports work with your Python environment
- Verify the common models are accessible from your service
- Test with simple mock data first, then add real AI integration
- Use print statements or logging to debug issues

Remember: We're more interested in your approach and problem-solving than perfect implementation. Focus on demonstrating your AI engineering skills and production coding practices.