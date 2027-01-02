import os
import logging
import psycopg
from fastapi import FastAPI
from fastapi.responses import JSONResponse
logger = logging.getLogger(__name__)
app = FastAPI(
    title="AskDesk API",
    description="AI-powered document question-answering system",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to AskDesk API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "AskDesk API is running"
    }


@app.get("/health/db")
def database_health():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": "DATABASE_URL is missing"}
        )

    try:
        with psycopg.connect(database_url, connect_timeout=5) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                result = cur.fetchone()

        return {
            "status": "ok",
            "database": "connected",
            "query_result": result[0]
        }

    except Exception:
        logger.exception("Database health check failed")

        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "database": "disconnected"
            }
        )