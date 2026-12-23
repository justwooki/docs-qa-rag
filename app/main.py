import os

import psycopg
from fastapi import FastAPI
from fastapi.responses import JSONResponse

url = os.environ["DATABASE_URL"]
app = FastAPI()


@app.get("/health")
def health():
    """Check that the database is reachable.

    Returns:
        HTTP 200 if the database responds, and HTTP 503 if it can't be reached.
    """
    try:
        with psycopg.connect(url) as conn:
            conn.execute("SELECT 1")
            return {"database": "ok"}
    except psycopg.OperationalError:
        return JSONResponse(content={"database": "error"}, status_code=503)
