"""
Schema definitions for API requests and responses
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class SchemaGeneratorRequest(BaseModel):
    """Request model for schema generation"""

    input: str = Field(..., description="System description for schema generation")

    class Config:
        json_schema_extra = {
            "example": {
                "input": "An e-commerce platform with users, products, orders, and payments"
            }
        }


class ReviewResultSchema(BaseModel):
    """Result from a schema review"""

    issues: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)
    score: float = Field(..., ge=0, le=10)


class SchemaGeneratorResponse(BaseModel):
    """Response model for schema generation"""

    schema: str = Field(..., description="Generated SQL schema")
    feedback: str = Field(..., description="Aggregated feedback from reviewers")
    score: float = Field(..., ge=0, le=10, description="Quality score")

    class Config:
        json_schema_extra = {
            "example": {
                "schema": "CREATE TABLE users (...)",
                "feedback": "Consider adding indexes...",
                "score": 8.5,
            }
        }


class HealthCheckResponse(BaseModel):
    """Health check response"""

    status: str = Field(default="healthy")
    version: str = Field(default="1.0.0")
