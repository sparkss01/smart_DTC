from fastapi import FastAPI
from pydantic import BaseModel
from common.myai import ask_ai

app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hello World"}

class Chat(BaseModel):
    question: str

@app.post("/chat")
async def dtc(ask_question: Chat):
    try:
        messages = [
            {"role":"system","content": "你是一个汽车维修专家，用户提问自己的汽车故障后，"
            "直接简单给出最可能的对应的汽车故障码前5位，再解释对应故障码的含义，列表呈现"},
            {"role": "user", "content": ask_question.question}
        ]
        answer = ask_ai(messages)
        return {"question": ask_question.question, "answer": answer}
    except Exception as e:
        raise e
