import time
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

# Home page
@app.get("/")
def home():
    return {"message": "Hello, FastAPI"}

# Digital timer
def timer_generator():
    start_time = time.time()
    while True:
        elapsed_time = time.time() - start_time
        yield f"Elapsed time: {elapsed_time:.2f} seconds\n"
        time.sleep(1)

@app.get("/timer")
def timer():
    return StreamingResponse(timer_generator(), media_type="text/plain")