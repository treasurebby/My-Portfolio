from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import json
from datetime import datetime

app = FastAPI(title="Treasure Ehiomhen Terminal Portfolio")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Load projects
with open("static/projects.json", "r", encoding="utf-8") as f:
    PROJECTS = json.load(f)

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "projects": PROJECTS,
        "visitor_count": 3128
    })

@app.post("/command")
async def command(cmd: str = Form(...)):
    responses = {
        "help": "Available → help | projects | resume | foodie | clear | date | whoami",
        "projects": "Check the projects section below",
        "foodie": "FoodieExpress → Flutter + FastAPI campus delivery app. 500+ real orders processed.",
        "resume": "CV downloaded! Check your downloads folder",
        "date": f"Today is {datetime.now():%B %d, %Y}",
        "whoami": "You are a legend typing commands on Treasure's portfolio",
        "clear": ""
    }
    return JSONResponse({"response": responses.get(cmd.lower().strip(), f"command not found: {cmd}")})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)