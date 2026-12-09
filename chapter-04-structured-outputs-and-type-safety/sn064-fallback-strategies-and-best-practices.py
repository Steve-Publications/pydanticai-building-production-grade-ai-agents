# Chapter 4: Structured Outputs and Type Safety
# Section: Fallback Strategies and Best Practices
# Language: python  |  source.md line 1471
from pydantic import BaseModel, Field

class WeatherReport(BaseModel):
    location: str = Field(description='City and state/country, e.g., "London, UK"')
    temperature_celsius: float = Field(description='Current temperature, rounded to nearest integer')
    conditions: str = Field(description='One of: sunny, cloudy, rainy, snowy, windy, foggy')
    humidity_percent: int = Field(ge=0, le=100, description='Relative humidity as a percentage')
