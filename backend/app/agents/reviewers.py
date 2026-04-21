"""
Reviewer agents for schema review
"""

from typing import Dict, List
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser

from app.core.config import settings
from app.core.constants import REVIEWERS_CONFIG, REVIEWER_SYSTEM_PROMPT_TEMPLATE
from app.schemas.models import ReviewResultSchema


class ReviewerFactory:
    """Factory for creating reviewer agents"""

    _instance = None
    _llm = None
    _parsers = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ReviewerFactory, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        """Initialize LLM and parsers"""
        self._llm = ChatOpenAI(
            model=settings.OPENAI_MODEL,
            temperature=settings.OPENAI_TEMPERATURE,
            api_key=settings.OPENAI_API_KEY,
        )

    def create_reviewer(self, role_key: str):
        """
        Create a reviewer agent for a specific role

        Args:
            role_key: Key from REVIEWERS_CONFIG

        Returns:
            Reviewer function
        """
        if role_key not in REVIEWERS_CONFIG:
            raise ValueError(f"Unknown reviewer role: {role_key}")

        config = REVIEWERS_CONFIG[role_key]
        parser = PydanticOutputParser(pydantic_object=ReviewResultSchema)

        system_prompt = REVIEWER_SYSTEM_PROMPT_TEMPLATE.format(
            role=config["role"],
            focus=config["focus"],
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                (
                    "human",
                    """Review the following SQL schema:

```sql
{schema}
```

{format_instructions}""",
                ),
            ]
        )

        def review(schema: str) -> ReviewResultSchema:
            """Review a schema"""
            messages = prompt.format_messages(
                schema=schema,
                format_instructions=parser.get_format_instructions(),
            )

            response = self._llm.invoke(messages)

            try:
                result = parser.parse(response.content)
                return result
            except Exception:
                # Fallback if parsing fails
                return ReviewResultSchema(
                    issues=["Failed to parse review"],
                    suggestions=[response.content],
                    score=5.0,
                )

        return review


# Create singleton factory
reviewer_factory = ReviewerFactory()


def get_reviewer(role_key: str):
    """Get a reviewer agent"""
    return reviewer_factory.create_reviewer(role_key)
