from fastapi import FastAPI
from app.api import events, auth, alerts


app = FastAPI(title='SentinelX', version='1.0')
app.include_router(auth.router, prefix='/api/auth')
app.include_router(events.router, prefix='/api/events')
app.include_router(alerts.router, prefix='/api/alerts')