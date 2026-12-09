
from fastapi import FastAPI


def main():
    app = FastAPI(title="CRUD API", version="1.0.0")
    return app



if __name__ == "__main__":
    import uvicorn

    app = main()
    uvicorn.run(app, host="0.0.0.0", port=8000)
    
