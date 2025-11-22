from fastapi import APIRouter, Body, status
from models import DivideRequest, DivideResponse

router = APIRouter(tags=["Operations"])


@router.post("/divide/", response_model=DivideResponse)
def divide_two_numbers(
    numbers: DivideRequest = Body(default=..., title="Number to operate")
):
    result = numbers.dividend / numbers.divisor
    return DivideResponse(
        statusCode=status.HTTP_201_CREATED, message="Division successful", result=result
    )
