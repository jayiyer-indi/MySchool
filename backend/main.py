from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "School is open for new term!", "status": "Classes begin"}
   