from fastapi import FastAPI
from pydantic import BaseModel
from app.brain import JarvisBrain

app = FastAPI(title="JARVIS AI OS Engine")
brain = JarvisBrain()

class ChatQuery(BaseModel):
    message: str

@app.post("/api/chat")
async def chat_endpoint(query: ChatQuery):
    response = brain.process_input(query.message)
    return {"reply": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)