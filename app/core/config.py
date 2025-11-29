import os
from pydantic_settings import BaseSettings, SettingsConfigDict

CURRENT_FILE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_FILE_DIR))
ENV_FILE_PATH = os.path.join(PROJECT_ROOT, ".env")

class Settings(BaseSettings):
    """
    Application Configuration using Pydantic Settings.
    Prioritizes environment variables (OS/Docker) over .env file values.
    """
    APP_NAME: str = "NusaTrip AI Planner"
    API_V1_STR: str = "/api/v1"
    
    # Critical Configuration: Must be provided via environment or .env
    GEMINI_API_KEY: str
    
    # Default model if not specified in environment
    GEMINI_MODEL_NAME: str = "gemini-2.0-flash"

    model_config = SettingsConfigDict(
        # Use the absolute path calculated above
        env_file=ENV_FILE_PATH,
        env_file_encoding="utf-8",
        case_sensitive=True,
        # Silently ignore extra variables in the .env file not defined in this class
        extra="ignore"
    )

settings = Settings()