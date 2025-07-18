# Evaluation Criteria for AI Engineer Assessment

## Scoring Overview

The assessment is scored out of 100 points across 6 main categories. Each category includes specific criteria and point allocations.

## 1. Functional Requirements (30 points)

### Tool Service Implementation (15 points)
- **GET /mcp/spec endpoint** (5 points)
  - Returns valid MCP specification JSON with tool definitions
  - Includes all required tools (search, synthesize)
  - Follows MCP protocol standards
- **POST /mcp/run/search endpoint** (5 points)
  - Searches mock data sources effectively
  - Returns structured ResearchResult objects
  - Handles parameters correctly
- **POST /mcp/run/synthesize endpoint** (5 points)
  - Synthesizes multiple results coherently
  - Returns ResearchSynthesis with insights
  - Provides appropriate confidence scores

### Agent Implementation (15 points)
- **POST /research endpoint** (8 points)
  - Accepts natural language research requests
  - Demonstrates intelligent tool selection
  - Orchestrates multiple tool calls appropriately
  - Returns comprehensive research reports
- **Agent reasoning quality** (7 points)
  - Shows clear decision-making process
  - Appropriate parameter generation for tools
  - Effective result integration and synthesis


## 2. AI/ML Integration (25 points)

### Agent Intelligence (15 points)
- **LLM integration for reasoning** (8 points)
  - Successfully integrates with AI API or model for agent reasoning
  - Demonstrates intelligent tool selection and sequencing
  - Generates appropriate parameters for tool calls
- **Natural language processing** (7 points)
  - Parses and understands research requests effectively
  - Generates human-readable research reports
  - Maintains context across tool calls

### Tool Intelligence (10 points)

- **Content processing** (6 points)
  - Summarizes and processes mock data intelligently
  - Extracts key insights and themes from research results
  - Assigns appropriate confidence scores
- **Value-added synthesis** (4 points)
  - Goes beyond simple data aggregation
  - Provides meaningful analysis and insights
  - Maintains source attribution and credibility assessment

## 3. Code Quality (15 points)

### Structure and Organization (8 points)
- **Code architecture** (4 points)
  - Clean separation of concerns
  - Logical file and function organization
  - Appropriate use of design patterns
- **Modularity** (4 points)
  - Functions are focused and reusable
  - Clear interfaces between components
  - Easy to extend and modify

### Python Best Practices (6 points)
- **Code style** (3 points)
  - Consistent formatting and naming
  - Appropriate use of type hints
  - Clear variable and function names
- **Documentation** (3 points)
  - Key functions have docstrings
  - Clear comments for complex logic
  - README updates if needed

### Data Models Usage (6 points)
- **Pydantic integration** (3 points)
  - Proper use of provided common models
  - Additional models created as needed
  - Validation working correctly
- **API contracts** (3 points)
  - Consistent request/response formats
  - Proper use of ToolRequest/ToolResponse
  - Clear parameter specifications

## 4. Error Handling and Robustness (15 points)

### MCP Protocol Compliance (5 points)
- **Protocol adherence** (3 points)
  - Proper MCP request/response format
  - Correct endpoint structure and naming
  - Standard error response format
- **Tool specification accuracy** (2 points)
  - Tool specs match actual implementation
  - Parameter validation matches specifications

### Input Validation (5 points)
- **Parameter validation** (3 points)
  - Validates required parameters
  - Handles type mismatches gracefully
  - Provides clear error messages
- **Edge case handling** (3 points)
  - Empty or invalid inputs
  - Extreme values (very long topics, etc.)
  - Malformed requests

### Agent-Tool Communication (5 points)
- **MCP call handling** (3 points)
  - Proper handling of tool service responses
  - Graceful degradation when tools fail
  - Appropriate retry logic for tool calls
- **Error propagation** (2 points)
  - Clear error messages from agent to user
  - Proper handling of tool service errors

### Logging and Monitoring (3 points)
- **Appropriate logging** (2 points)
  - Logs important operations and errors
  - Appropriate log levels
  - Structured logging format
- **Error context** (1 point)
  - Error messages include helpful context
  - Stack traces captured for debugging

## 5. API Design (10 points)

### RESTful Design (5 points)
- **HTTP methods** (2 points)
  - Appropriate use of GET/POST
  - Correct status codes returned
  - Proper content types
- **Endpoint structure** (3 points)
  - Clear, logical URL structure
  - Consistent naming conventions
  - Follows provided specifications

### Response Quality (5 points)
- **Response format** (3 points)
  - Consistent JSON structure
  - Includes appropriate metadata
  - Success/error format consistency
- **Data completeness** (2 points)
  - All required fields present
  - Useful additional metadata
  - Proper confidence scoring

## 6. Overall Implementation (15 points)

### Architecture Design (8 points)
- **Component separation** (4 points)
  - Clear separation between agent and tool service
  - Proper MCP communication layer
  - Modular, extensible design
- **Integration quality** (4 points)
  - Smooth agent-tool service interaction
  - Effective end-to-end workflow
  - Consistent data flow between components

### Completeness (7 points)
- **Time management** (3 points)
  - Core functionality implemented within time limit
  - Appropriate prioritization of features
  - Working end-to-end solution
- **Polish** (2 points)
  - Solution feels complete and professional
  - No obvious bugs or broken functionality
  - Good user experience

### Innovation and Extras (5 points)
- **Creative solutions** (3 points)
  - Interesting approaches to research/synthesis
  - Thoughtful handling of edge cases
  - Novel features or improvements
- **Production readiness** (2 points)
  - Configuration management
  - Docker support
  - Performance considerations

## Bonus Points (up to 5 points)

- **Exceptional AI integration** - Particularly sophisticated use of AI/ML
- **Outstanding architecture** - Exemplary code organization and design
- **Novel features** - Creative additions that enhance functionality
- **Performance optimization** - Async implementation, caching, etc.
- **Comprehensive testing approach** - Clear testing strategy and examples

## Red Flags (Point Deductions)

- **Hardcoded credentials** (-10 points)
- **No error handling** (-5 points)
- **Doesn't follow provided models** (-5 points)
- **Major functionality missing** (-10 points)
- **Unstructured/messy code** (-5 points)
- **Doesn't run/major bugs** (-15 points)

## Grading Scale

- **90-100**: Exceptional - Ready for senior-level work
- **80-89**: Strong - Good hire with minor areas for improvement
- **70-79**: Adequate - Would consider with some reservations
- **60-69**: Below expectations - Significant gaps in key areas
- **Below 60**: Not recommended - Major deficiencies

## Evaluation Process

1. **Automated checks** - Verify service starts and endpoints respond
2. **Manual testing** - Test with provided scenarios and edge cases
3. **Code review** - Assess architecture, quality, and best practices
4. **Feature evaluation** - Test AI integration and research quality
5. **Discussion** - Candidate explains design decisions and trade-offs