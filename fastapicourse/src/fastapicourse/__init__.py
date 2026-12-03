import uvicorn


def main() -> None:
    uvicorn.run("fastapicourse.main:app", reload=True)
