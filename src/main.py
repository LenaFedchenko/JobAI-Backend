import uvicorn
from starlette.middleware.cors import CORSMiddleware

from src.core import settings
from fastapi import FastAPI
from src.modules import auth_router, resume_router, vacancy_router, applications_router, analyses_router

app = FastAPI(
    title="JobAI"
)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    auth_router
)
app.include_router(
    resume_router
)
app.include_router(
    vacancy_router
)
app.include_router(
    applications_router
)
app.include_router(
    analyses_router
)
@app.get("/")
async def root():
    return {
        "message": "JobAI API is running"
    }

if __name__ == "__main__":
    uvicorn.run(app, host=settings.run.host, port=settings.run.port)