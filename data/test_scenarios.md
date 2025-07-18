# Test Scenarios for Dual Research System

This document provides comprehensive test scenarios for both the Research Tools Service (MCP) and Research Agent (Orchestrator).

## Research Tools Service Tests (Port 8001)

### 1. Health Check
```bash
curl http://localhost:8001/
```
Expected: 200 OK with status message

### 2. MCP Specification
```bash
curl http://localhost:8001/mcp/spec
```
Expected: MCPSpec JSON with tool descriptions (search, synthesize, analyze)

### 3. Search Tool - Basic Query
```bash
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{
    "params": {
      "query": "renewable energy storage",
      "max_results": 3
    }
  }'
```
Expected: ToolResponse with ResearchResult objects from mock data

### 4. Search Tool - With Source Filter
```bash
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{
    "params": {
      "query": "quantum computing finance",
      "sources": ["academic", "financial"],
      "max_results": 5
    }
  }'
```
Expected: Filtered results from specified source types

### 5. Synthesize Tool
```bash
curl -X POST http://localhost:8001/mcp/run/synthesize \
  -H "Content-Type: application/json" \
  -d '{
    "params": {
      "results": [
        {
          "title": "Solid-State Battery Breakthrough",
          "content": "MIT researchers developed new battery technology",
          "source": "MIT Technology Review",
          "confidence": 0.9
        },
        {
          "title": "Grid Storage Deployment", 
          "content": "Utilities installing large-scale battery systems",
          "source": "Energy Storage News",
          "confidence": 0.85
        }
      ],
      "focus": "energy storage trends"
    }
  }'
```
Expected: ResearchSynthesis with intelligent summary and insights

## Research Agent Tests (Port 8000)

### 6. Health Check
```bash
curl http://localhost:8000/
```
Expected: 200 OK with agent status

### 7. Basic Research Request
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{
    "request": "What are the latest trends in renewable energy storage?"
  }'
```
Expected: Comprehensive research report showing agent reasoning and tool orchestration

### 8. Complex Research Request
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{
    "request": "Compare the effectiveness of different sustainable agriculture techniques and their impact on food security",
    "context": {
      "focus": "developing countries",
      "timeframe": "2024"
    }
  }'
```
Expected: Multi-step research showing intelligent tool selection and synthesis

### 9. Domain-Specific Research
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{
    "request": "How is quantum computing being applied in financial services?"
  }'
```
Expected: Agent should search relevant topics and synthesize findings

## Error Handling Tests

### 10. Tools Service - Invalid Tool
```bash
curl -X POST http://localhost:8001/mcp/run/nonexistent \
  -H "Content-Type: application/json" \
  -d '{"params": {}}'
```
Expected: 404 Not Found with error message

### 11. Tools Service - Missing Parameters
```bash
curl -X POST http://localhost:8001/mcp/run/search \
  -H "Content-Type: application/json" \
  -d '{"params": {}}'
```
Expected: 400 Bad Request with validation error

### 12. Agent - Empty Request
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"request": ""}'
```
Expected: 400 Bad Request with validation error

### 13. Agent - Tools Service Unavailable
Stop the tools service and test:
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"request": "test research"}'
```
Expected: Graceful error handling with appropriate error message

## Integration Tests

### 14. Full End-to-End Workflow
1. Start both services
2. Agent receives research request
3. Agent calls tools service for search
4. Agent calls tools service for synthesis
5. Agent returns comprehensive report

### 15. Service Communication Test
Monitor network traffic between services to verify:
- Agent makes proper MCP calls to tools service
- Tools service returns proper MCP responses
- Agent handles tool responses correctly

### 16. Mock Data Coverage Test
Test queries that should match different mock data categories:
- "renewable energy" -> renewable_energy_storage data
- "remote work" -> remote_work_productivity data
- "quantum computing" -> quantum_computing_finance data
- "sustainable agriculture" -> sustainable_agriculture data
- "mental health apps" -> mental_health_apps data

## Performance Tests

### 17. Concurrent Agent Requests
Send multiple research requests simultaneously:
```bash
# Run these concurrently
curl -X POST http://localhost:8000/research -H "Content-Type: application/json" -d '{"request": "AI trends"}' &
curl -X POST http://localhost:8000/research -H "Content-Type: application/json" -d '{"request": "Climate tech"}' &
curl -X POST http://localhost:8000/research -H "Content-Type: application/json" -d '{"request": "Fintech innovation"}' &
wait
```

### 18. Large Context Research
```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{
    "request": "Provide a comprehensive analysis of emerging technologies across renewable energy, quantum computing, sustainable agriculture, and mental health applications, focusing on their interconnections and potential for solving global challenges"
  }'
```

## Expected Response Formats

### Tools Service Response (MCP)
```json
{
  "success": true,
  "result": {
    "results": [
      {
        "title": "...",
        "content": "...",
        "source": "...",
        "confidence": 0.9
      }
    ]
  },
  "error": null,
  "metadata": {
    "execution_time": "0.5s",
    "data_source": "mock_research_data"
  }
}
```

### Agent Response
```json
{
  "success": true,
  "report": "Comprehensive research findings...",
  "synthesis": {
    "summary": "...",
    "key_findings": ["...", "..."],
    "sources_used": ["...", "..."],
    "confidence": 0.87
  },
  "error": null,
  "metadata": {
    "tools_called": ["search", "synthesize"],
    "total_execution_time": "2.1s",
    "reasoning_steps": 3
  }
}
```

### Error Response Format
```json
{
  "success": false,
  "result": null,
  "error": "Descriptive error message",
  "metadata": {
    "error_code": "VALIDATION_ERROR",
    "timestamp": "2024-03-15T10:30:00Z",
    "service": "research_agent"
  }
}
```

## Testing Strategy

1. **Start with Tools Service**: Test MCP endpoints independently
2. **Test Agent Separately**: Verify agent logic without tools dependency
3. **Integration Testing**: Test full agent → tools communication
4. **Error Scenarios**: Verify graceful degradation
5. **Performance**: Check under load and edge cases

## Debugging Tips

- Check service logs for both components
- Verify MCP protocol compliance
- Test tools service independently first
- Monitor HTTP traffic between services
- Validate against provided data models