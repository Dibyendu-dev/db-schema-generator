"""
Schema generator agent
"""

from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

from app.core.config import settings
from app.core.constants import GENERATOR_SYSTEM_PROMPT


class SchemaGenerator:
    """Agent responsible for generating SQL schemas"""

    def __init__(self):
        self.llm = ChatOpenAI(
            model=settings.OPENAI_MODEL,
            temperature=settings.OPENAI_TEMPERATURE,
            api_key=settings.OPENAI_API_KEY,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", GENERATOR_SYSTEM_PROMPT),
                (
                    "human",
                    """Generate a SQL schema based on the following requirements:

User Input:
{user_input}

Previous Feedback (if any):
{aggregated_feedback}

Generate the schema:""",
                ),
            ]
        )

    def generate(self, user_input: str, aggregated_feedback: str = "") -> str:
        """
        Generate a SQL schema

        Args:
            user_input: User's system description
            aggregated_feedback: Feedback from previous iterations

        Returns:
            Generated SQL schema
        """
        messages = self.prompt.format_messages(
            user_input=user_input,
            aggregated_feedback=aggregated_feedback or "None",
        )

        response = self.llm.invoke(messages)
        return response.content
