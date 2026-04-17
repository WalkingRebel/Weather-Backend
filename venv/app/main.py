from fastapi import FastAPI
from app.routes import weather
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(weather.router)

@app.get("/")
def root():
    return {"message": "Weather API is runnig"}
