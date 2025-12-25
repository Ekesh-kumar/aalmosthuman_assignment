from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from app.routes.manage_agents import agents_management_router
from app.routes.auth_routes import auth_router
from app.core.logging import setup_logging
from app.core.errors import (
    http_exception_handler,
    validation_exception_handler,
    unhandled_exception_handler,
)

# Initialize FastAPI app
app = FastAPI(title="DB CRUD API", version="1.0.0")

setup_logging()

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

app.include_router(agents_management_router, prefix="/agents", tags=["Agents Management"])
app.include_router(auth_router, prefix="/auth", tags=["Authentication"])