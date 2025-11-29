from fastapi import APIRouter, status
from app.models.schemas import TripPlanRequest, ItineraryResponse
from app.services.gemini import generate_smart_itinerary

router = APIRouter()

@router.post(
    "/smart-plan", 
    response_model=ItineraryResponse, 
    status_code=status.HTTP_200_OK,
    summary="Generate Smart Itinerary",
    description="Generates a multi-day travel itinerary based on user preferences using GenAI."
)
async def create_smart_plan(request: TripPlanRequest):
    """
    Endpoint to generate a travel itinerary.
    No authentication required (Public or Gateway managed).
    No database storage.
    """
    result = await generate_smart_itinerary(request)
    
    return ItineraryResponse(
        success=True,
        message="Itinerary generated successfully.",
        data=result
    )