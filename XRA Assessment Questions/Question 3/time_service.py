from fastapi import FastAPI
from datetime import datetime
import uvicorn

app = FastAPI()
@app.get("datetime")
def get_current_time():
    datetimeSA =datetime.now()

    return {
        "current_date" : datetimeSA.strftime("%Y-%m-%d"),
        "current_time" : datetimeSA.strftime("%H:%M:%S")
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
