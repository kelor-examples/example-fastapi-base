from pathlib import Path

from fastapi import FastAPI
from fastapi.routing import APIRoute
from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.core.config import settings

# isort: off
# kelor:imports
# kelor:imports:end
# isort: on

FRONTEND_DIR = Path(__file__).parent / "frontend"


def custom_generate_unique_id(route: APIRoute) -> str:
    # A route without tags, such as one a Block adds, is named by itself.
    if not route.tags:
        return route.name
    return f"{route.tags[0]}-{route.name}"


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    generate_unique_id_function=custom_generate_unique_id,
)

# Middleware added here runs inside CORS: the middleware added last runs
# first, so CORS headers reach every response, a Block's included.
# kelor:middleware
# kelor:middleware:end

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_HOST],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)
# kelor:routes
# kelor:routes:end
app.frontend("/", directory=FRONTEND_DIR)
