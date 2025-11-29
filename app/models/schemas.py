from pydantic import BaseModel, Field, field_validator, model_validator
from typing import List, Optional, Literal
from datetime import date

class TripPlanRequest(BaseModel):
    """
    DTO for Trip Planning Request.
    Validates user input before sending to the AI service.
    """
    travel_destination: str = Field(..., min_length=1, description="Target city or region")
    start_date: Optional[date] = Field(None, description="Trip start date (YYYY-MM-DD)")
    end_date: Optional[date] = Field(None, description="Trip end date (YYYY-MM-DD)")
    trip_duration: Optional[int] = Field(None, gt=0, description="Duration in days if dates are not specific")
    
    activity_preferences: List[str] = Field(..., min_length=1, description="List of preferred activities")
    travel_budget: float = Field(..., ge=0, description="Total budget in IDR")
    
    travel_style: Literal[
        "Solo traveler", 
        "Romantic couple", 
        "Family with children", 
        "Backpacker", 
        "Luxury traveler"
    ]
    activity_intensity: Literal["Relaxed", "Balanced", "Full"]

    @model_validator(mode='after')
    def validate_dates_or_duration(self):
        """
        Ensures that either specific dates (start & end) or a duration is provided.
        Validates that end_date is after start_date.
        """
        start = self.start_date
        end = self.end_date
        duration = self.trip_duration

        if not ((start and end) or duration):
            raise ValueError("Must provide either 'start_date' and 'end_date', or 'trip_duration'.")
        
        if start and end and start > end:
            raise ValueError("End date cannot be before start date.")
            
        return self

class ItineraryResponse(BaseModel):
    """
    Standardized response wrapper.
    The actual itinerary structure is dynamic JSON, so we use dict/list.
    """
    success: bool = True
    message: str
    data: dict