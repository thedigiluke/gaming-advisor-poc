from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

Platform = Literal["PS4", "PS5"]
Locale = Literal["it-IT", "en-GB"]

class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str | None = None
    platforms: list[Platform] = Field(default_factory=list)
    genres: list[str] = Field(default_factory=list)
    release_year_from: int | None = Field(default=None, ge=1970, le=2100)
    release_year_to: int | None = Field(default=None, ge=1970, le=2100)
    region: str = Field(default="IT", min_length=2, max_length=2)
    locale: Locale = "it-IT"
    limit: int = Field(default=10, ge=1, le=50)

class RecommendationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    platforms: list[Platform] = Field(default_factory=list)
    genres: list[str] = Field(default_factory=list)
    perspective: Literal["FIRST_PERSON","THIRD_PERSON","TOP_DOWN","ANY"] = "ANY"
    difficulty: Literal["EASY","MEDIUM","HARD","ANY"] = "ANY"
    narrative_importance: Literal["LOW","MEDIUM","HIGH","ANY"] = "ANY"
    combat_style: list[str] = Field(default_factory=list)
    reference_games: list[str] = Field(default_factory=list)
    exclude_game_ids: list[str] = Field(default_factory=list)
    region: str = Field(default="IT", min_length=2, max_length=2)
    locale: Locale = "it-IT"
    limit: int = Field(default=5, ge=1, le=10)
