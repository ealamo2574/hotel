from fastapi import Request
from fastapi.responses import JSONResponse
# Fix: import incorrecto 'from .exceptions' -> 'from .auth_exceptions'
from .auth_exceptions import UserNotFoundError, InvalidCredentialsError
from main import app
@app.exception_handler(UserNotFoundError)
async def user_not_found_handler(request: Request, exc: UserNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": "User not found"}
    )
@app.exception_handler(InvalidCredentialsError)
async def invalid_credentials_handler(request: Request, exc: InvalidCredentialsError):
    return JSONResponse(
        status_code=401,
        content={"detail": "Invalid username or password"}
    )