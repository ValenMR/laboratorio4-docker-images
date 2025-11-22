from pydantic import BaseModel, Field, field_validator


class WelcomeMessage(BaseModel):
    status_code: int = Field(..., alias="statusCode", example=200, ge=100, lt=600)
    message: str = Field(..., example="Welcome to Lab 4 API", min_length=5)


class DivideRequest(BaseModel):
    dividend: float = Field(..., title="Number to be divided", example=10.0)
    divisor: float = Field(..., title="Divisor number", example=2.0)

    @field_validator("divisor")
    def validate_divisor(cls, value):
        if value == 0:
            raise ValueError("Divisor cannot be zero")
        return value
    
class DivideResponse(WelcomeMessage):
    result: float = Field(..., title="Result of the division", example=5.0)