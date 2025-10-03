from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
   model_config = SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8",
    case_sensitive=False,
    extra="ignore",
   ) 

   bot_token: str = Field(..., description="Telegram bot token")
   admin_ids: list[int] = Field(default_factory=list, description="List of admin user IDs")
   fatsecret_cid: str = Field(..., description="Client ID for FatSecret")
   fatsecret_secret: str = Field(..., description="Client Secret for FatSecret")
   database_url: str = Field(default="data/bot.db", description="Database connection URL")

   log_level: str = Field(default="INFO", description="LOG_LEVEL")
   log_rotation: str = Field(default="100 MB", alias="LOG_ROTATION", description="Log rotation size")
   log_retention: str = Field(default="30 days", alias="LOG_RETENTION", description="Log retention period"  )
   log_format: str = Field(
      default="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
      alias="LOG_FORMAT",
   )

   @field_validator("admin_ids", mode="before")
   @classmethod
   def parse_admin_ids(cls, v):
      if isinstance(v, str):
         return [int(i) for i in v.split(",") if i.strip().isdigit()]
      return v

settings = Settings()