import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router as api_router
from db.base import init_db
from services.sync import start_sync_loop


app = FastAPI(
	title="bahn-abgefahren-backend",
	description="Backend for the 'Bahn-Abgefahren' Betting App",
	version="0.1.0",
)

app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_methods=["*"],
	allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
	init_db()


#@app.on_event("startup")
#async def on_startup_sync():
#	asyncio.create_task(start_sync_loop())


app.include_router(api_router)