# 11. Подключи router в main.py
# В main.py должно быть только главное:
# создать FastAPI app
# подключить auth router
# добавить тестовый root route
# main.py не должен быть большим.
import uvicorn

from core import settings
from modules import auth_router
from fastapi import FastAPI

app = FastAPI(
    title="JobAI"
)

app.include_router(
    auth_router
)
@app.get("/")
async def root():
    return {
        "message": "JobAI API is running"
    }

if __name__ == "__main__":
    uvicorn.run(app, host=settings.run.host, port=settings.run.port)