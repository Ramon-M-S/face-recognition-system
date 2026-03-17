from fastapi import FastAPI

app = FastAPI(
    title="Face Recognition System",
    description="API para reconhecimento facial e gestão de usuários",
    version="0.1.0"
)

@app.get("/", tags=["Health"])
async def root():
    return {"message": "Face Recognition API is online"}