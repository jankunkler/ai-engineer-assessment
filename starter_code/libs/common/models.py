"""
Shared models for MCP (Model Context Protocol) and research functionality.
"""
from typing import Dict, List, Any, Optional
from pydantic import BaseModel, Field


class ToolParameter(BaseModel):
    """Definition of a tool parameter."""
    name: str
    type: str
    description: str
    required: bool = True
    default: Optional[Any] = None


class ToolSpec(BaseModel):
    """Specification for an MCP tool."""
    name: str
    description: str
    parameters: List[ToolParameter]


class MCPSpec(BaseModel):
    """MCP (Model Context Protocol) specification for a tool service."""
    name: str
    description: str
    version: str
    tools: List[ToolSpec]


class AgentRequest(BaseModel):
    """Request to the research agent."""
    request: str = Field(description="Natural language research request")
    context: Optional[Dict[str, Any]] = Field(default=None, description="Additional context")


class AgentResponse(BaseModel):
    """Response from the research agent."""
    success: bool
    report: Optional[str] = None
    synthesis: Optional[ResearchSynthesis] = None
    error: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class ToolRequest(BaseModel):
    """Request to execute a tool."""
    params: Dict[str, Any] = Field(default_factory=dict)


class ToolResponse(BaseModel):
    """Response from tool execution."""
    success: bool
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class ResearchQuery(BaseModel):
    """Research query model."""
    topic: str
    depth: str = Field(default="medium", description="Research depth: shallow, medium, deep")
    sources: Optional[List[str]] = Field(default=None, description="Preferred sources or domains")
    max_results: int = Field(default=5, description="Maximum number of results to return")


class ResearchResult(BaseModel):
    """Individual research result."""
    title: str
    content: str
    source: str
    confidence: float = Field(ge=0.0, le=1.0, description="Confidence score for the result")
    metadata: Optional[Dict[str, Any]] = None


class ResearchSynthesis(BaseModel):
    """Synthesized research findings."""
    summary: str
    key_findings: List[str]
    sources_used: List[str]
    confidence: float = Field(ge=0.0, le=1.0)
    results: List[ResearchResult]
    metadata: Optional[Dict[str, Any]] = None