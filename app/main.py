from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError

from app.core.exceptions import validation_exception_handler

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.user import router as user_router
from app.api.v1.endpoints.role import router as role_router
from app.api.v1.endpoints.role_permission import router as role_permission_router
from app.api.v1.endpoints.module_permission import router as module_permission_router
from app.api.v1.endpoints.user_permission import (
    router as user_permission_router
)

app = FastAPI(title="Exchange Backend")

app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(role_router)
app.include_router(role_permission_router)
app.include_router(module_permission_router)
app.include_router(user_permission_router)


@app.get("/")
def root():
    return {"success": True, "message": "Backend Running"}
