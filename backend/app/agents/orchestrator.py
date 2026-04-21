"""
LangGraph orchestrator for schema generation workflow
"""

from typing import TypedDict, Dict, List
from langgraph.graph import StateGraph, END

from app.agents.generator import SchemaGenerator
from app.agents.reviewers import get_reviewer
from app.core.config import settings
from app.core.constants import REVIEWERS_CONFIG
from app.schemas.models import ReviewResultSchema


class SchemaState(TypedDict):
    """State for schema generation workflow"""

    user_input: str
    schema: str
    reviews: Dict[str, ReviewResultSchema]
    aggregated_feedback: str
    score: float
    iteration: int


class SchemaOrchestrator:
    """Orchestrates the schema generation workflow using LangGraph"""

    def __init__(self):
        self.generator = SchemaGenerator()
        self.max_iterations = settings.MAX_ITERATIONS
        self.score_threshold = settings.SCORE_THRESHOLD
        self._build_graph()

    def _build_graph(self):
        """Build the LangGraph workflow"""
        builder = StateGraph(SchemaState)

        # Add nodes
        builder.add_node("generate", self._generator_node)
        builder.add_node("review", self._review_node)
        builder.add_node("aggregate", self._aggregate_node)

        # Set entry point
        builder.set_entry_point("generate")

        # Add edges
        builder.add_edge("generate", "review")
        builder.add_edge("review", "aggregate")
        builder.add_conditional_edges(
            "aggregate",
            self._decide,
            {
                "continue": "generate",
                "end": END,
            },
        )

        self.graph = builder.compile()

    def _generator_node(self, state: SchemaState) -> Dict:
        """Generate schema node"""
        schema = self.generator.generate(
            state["user_input"],
            state.get("aggregated_feedback", ""),
        )
        return {
            "schema": schema,
            "iteration": state["iteration"] + 1,
        }

    def _review_node(self, state: SchemaState) -> Dict:
        """Review schema node"""
        reviews = {}
        for role_key in REVIEWERS_CONFIG:
            try:
                reviewer = get_reviewer(role_key)
                result = reviewer(state["schema"])
                reviews[role_key] = result
            except Exception as e:
                reviews[role_key] = ReviewResultSchema(
                    issues=[f"Review failed: {str(e)}"],
                    suggestions=[],
                    score=0.0,
                )
        return {"reviews": reviews}

    def _aggregate_node(self, state: SchemaState) -> Dict:
        """Aggregate reviews node"""
        all_suggestions = []
        scores = []

        for review in state["reviews"].values():
            all_suggestions.extend(review.suggestions)
            scores.append(review.score)

        avg_score = sum(scores) / len(scores) if scores else 0.0

        return {
            "aggregated_feedback": "\n".join(all_suggestions),
            "score": avg_score,
        }

    def _decide(self, state: SchemaState) -> str:
        """Decide whether to continue or end"""
        if state["iteration"] >= self.max_iterations:
            return "end"
        if state["score"] >= self.score_threshold:
            return "end"
        return "continue"

    def run(self, user_input: str) -> Dict:
        """
        Run the orchestration workflow

        Args:
            user_input: User's system description

        Returns:
            Final schema generation result
        """
        initial_state: SchemaState = {
            "user_input": user_input,
            "schema": "",
            "reviews": {},
            "aggregated_feedback": "",
            "score": 0.0,
            "iteration": 0,
        }

        result = self.graph.invoke(initial_state)
        return result


# Create singleton orchestrator
_orchestrator: SchemaOrchestrator | None = None


def get_orchestrator() -> SchemaOrchestrator:
    """Get or create the orchestrator"""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = SchemaOrchestrator()
    return _orchestrator
