from fastapi import FastAPI

from api.routes import router as api_router
from db.base import init_db


app = FastAPI(
	title="bahn-abgefahren-backend",
	description="Backend for the 'Bahn-Abgefahren' Betting App",
	version="0.1.0",
)


@app.on_event("startup")
def on_startup():
	init_db()


app.include_router(api_router)
