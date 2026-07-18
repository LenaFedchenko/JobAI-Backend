import uvicorn

from src.core import settings
from fastapi import FastAPI
from src.modules import auth_router, resume_router, vacancy_router, applications_router, analyses_router

app = FastAPI(
    title="JobAI"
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