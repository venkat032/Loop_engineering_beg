from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles
import json


load_dotenv()

client = OpenAI()

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

TARGET_SCORE = 90
MAX_ITERATIONS = 5


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.post("/generate")
def generate(data: QuestionRequest):

    answer = ""
    feedback = ""

    iterations = []

    for i in range(MAX_ITERATIONS):

        if answer == "":
            prompt = f"""
            Answer this question:

            {data.question}
            """
        else:
            prompt = f"""
            Improve this answer using the feedback.

            Current Answer:
            {answer}

            Feedback:
            {feedback}
            """

        response = client.responses.create(
            model="gpt-5",
            input=prompt
        )

        answer = response.output_text

        evaluation = client.responses.create(
            model="gpt-5",
            input=f"""
            You are an expert reviewer.

            Score this answer from 0-100.

            Return only JSON.

            {{
                "score": number,
                "feedback": "text"
            }}

            Answer:
            {answer}
            """
        )

        result = json.loads(evaluation.output_text)

        score = result["score"]
        feedback = result["feedback"]

        iterations.append({
            "iteration": i + 1,
            "score": score,
            "feedback": feedback
        })

        if score >= TARGET_SCORE:
            break

    return JSONResponse({
        "iterations": iterations,
        "final_answer": answer
    })