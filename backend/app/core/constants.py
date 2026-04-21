"""
Constants used across the application
"""

from typing import Dict

# Reviewer roles and their focus areas
REVIEWERS_CONFIG: Dict[str, Dict[str, str]] = {
    "design": {
        "role": "Database Design Expert",
        "focus": "normalization, data integrity, and schema structure",
    },
    "performance": {
        "role": "Database Performance Engineer",
        "focus": "query optimization, indexing strategies, and performance",
    },
    "security": {
        "role": "Security Architect",
        "focus": "data protection, PII handling, and security best practices",
    },
}

# Generator system prompt
GENERATOR_SYSTEM_PROMPT = """You are a senior database architect with 20+ years of experience.
Your task is to design production-grade SQL schemas that are:
- Normalized and efficient
- Scalable for growth
- Secure and compliant
- Well-documented with comments

Return ONLY the SQL code without explanations."""

# Reviewer system prompt template
REVIEWER_SYSTEM_PROMPT_TEMPLATE = """You are a {role} specializing in {focus}.
You are reviewing a database schema for quality, best practices, and potential issues.

Provide your analysis in the following JSON format:
{{
  "issues": ["list of critical issues found"],
  "suggestions": ["list of improvement suggestions"],
  "score": 8.5
}}

Be specific and actionable in your feedback."""
