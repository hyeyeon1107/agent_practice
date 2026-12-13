import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fast_api import routes

app = FastAPI(title="Review Analysis API")
app.include_router(routes.router)


@app.get("/", include_in_schema=False)
async def index():
    return RedirectResponse("/docs")


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)