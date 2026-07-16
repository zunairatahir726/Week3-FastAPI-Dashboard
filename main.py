from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import joblib

app = FastAPI()

templates = Jinja2Templates(directory="templates")

model = joblib.load("model (1).joblib")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    lagging_reactive: float = Form(...),
    leading_reactive: float = Form(...),
    co2: float = Form(...),
    lagging_pf: float = Form(...),
    leading_pf: float = Form(...),
    nsm: float = Form(...),
    weekstatus: float = Form(...),
    dayofweek: float = Form(...),
    loadtype: float = Form(...),
    hour: float = Form(...),
    month: float = Form(...),
    pf_ratio: float = Form(...)
):

    data = [[
        lagging_reactive,
        leading_reactive,
        co2,
        lagging_pf,
        leading_pf,
        nsm,
        weekstatus,
        dayofweek,
        loadtype,
        hour,
        month,
        pf_ratio
    ]]

    prediction = model.predict(data)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "prediction": round(float(prediction[0]), 2)
        }
    )