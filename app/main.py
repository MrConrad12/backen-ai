from fastapi import FastAPI
from app.api.endpoints import chat,image, todo

app = FastAPI(title="AI Backend with FastAPI, LangChain & Hugging Face")

app.include_router(chat.router, prefix="/api/chat", tags=["Chatbot"])
app.include_router(image.router, prefix="/api/images", tags=["Images"])  
app.include_router(todo.router, prefix="/api/todos", tags=["Todo"])

@app.get("/")
def home():
    return {"message": "Welcome to AI Backend!"}
