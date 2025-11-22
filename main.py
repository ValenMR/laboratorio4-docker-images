from fastapi import FastAPI, status, Request
from models import WelcomeMessage
from routes import router as divide_router

app = FastAPI()


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = (
        "max-age=31536000; includeSubDomains; preload"
    )
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    return response


app.include_router(divide_router, prefix="/operations")


@app.get(
    "/",
    status_code=status.HTTP_200_OK,
    summary="Returns welcome message",
    response_description="Application JSON with basic hello world message",
    response_model=WelcomeMessage,
)
def read_root():
    return WelcomeMessage(statusCode=200, message="Welcome to Lab 4 API")
