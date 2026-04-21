"""
API routes for schema generation
"""

from fastapi import APIRouter, HTTPException
from app.schemas.models import SchemaGeneratorRequest, SchemaGeneratorResponse
from app.agents.orchestrator import get_orchestrator
from app.utils.validators import validate_schema

router = APIRouter()


@router.post("/run", response_model=SchemaGeneratorResponse)
async def generate_schema(request: SchemaGeneratorRequest) -> SchemaGeneratorResponse:
    """
    Generate a database schema based on user input

    Args:
        request: Schema generation request

    Returns:
        Schema generation response with schema, feedback, and score
    """
    try:
        # Validate input
        if not request.input.strip():
            raise HTTPException(status_code=400, detail="Input cannot be empty")

        # Get orchestrator and run workflow
        orchestrator = get_orchestrator()
        result = orchestrator.run(request.input)

        # Validate generated schema
        is_valid, error = validate_schema(result["schema"])
        feedback = (
            error if not is_valid else result.get("aggregated_feedback", "")
        )

        return SchemaGeneratorResponse(
            schema=result["schema"],
            feedback=feedback,
            score=float(result["score"]),
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
