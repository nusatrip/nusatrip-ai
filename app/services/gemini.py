import json
import logging
from google import genai
from google.genai import types
from fastapi import HTTPException, status
from app.core.config import settings
from app.models.schemas import TripPlanRequest
from app.services.prompt_templates import format_gemini_prompt

# Configure Service Logger
logger = logging.getLogger("uvicorn.error")

def get_client() -> genai.Client:
    """
    Initializes the Gemini Client based on the official Quickstart documentation.
    """
    if not settings.GEMINI_API_KEY:
        logger.error("GEMINI_API_KEY is missing in configuration.")
        raise ValueError("API Key configuration error.")
    
    # Per docs: client = genai.Client(api_key=...)
    return genai.Client(api_key=settings.GEMINI_API_KEY)

async def generate_smart_itinerary(user_input: TripPlanRequest) -> dict:
    """
    Generates itinerary.
    """
    try:
        client = get_client()
        prompt = format_gemini_prompt(user_input)
        
        logger.info(f"Dispatching request to model: {settings.GEMINI_MODEL_NAME}")

        # Configuration for JSON enforcement
        generate_config = types.GenerateContentConfig(
            temperature=0.7,
            response_mime_type="application/json"
        )

        # Usage of 'client.aio' for asynchronous operations in FastAPI
        response = await client.aio.models.generate_content(
            model=settings.GEMINI_MODEL_NAME,
            contents=prompt,
            config=generate_config
        )

        if not response.text:
             logger.warning("Received empty response payload from AI service.")
             raise ValueError("Empty response received from AI service.")

        # Parse JSON response
        return json.loads(response.text)

    except json.JSONDecodeError as json_err:
        logger.error(f"JSON serialization failed: {json_err}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="The AI service returned malformed data."
        )
    except Exception as e:
        logger.error(f"AI Service Execution Error: {str(e)}")
        # Specific error handling for Model Not Found
        if "404" in str(e):
             raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Model '{settings.GEMINI_MODEL_NAME}' not found. Verify your API Key and Model Name."
            )
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI Service is currently unavailable."
        )