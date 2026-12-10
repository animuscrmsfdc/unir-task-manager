from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routers import tasks

app = FastAPI(title="Task manager API")
app.include_router(tasks.router)


@app.exception_handler(RequestValidationError)
def validation_error(request, exc):
    errors = [{"type": e["type"], "loc": e["loc"], "msg": e["msg"]} for e in exc.errors()]
    return JSONResponse(status_code=422, content={"detail": errors})
