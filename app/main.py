from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

from app.services.chatbot_service import get_chatbot_response

app = FastAPI()

templates = Jinja2Templates(directory="app/templates")

conversation = []

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "conversation": conversation
        }
    )


@app.post("/chat")
def chat(request: Request, message: str = Form(...)):

    response = get_chatbot_response(message)

    conversation.append({
        "user": message,
        "bot": response
    })

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "conversation": conversation
        }
    )