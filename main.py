from fastapi import FastAPI

app = FastAPI()

@app.get("/tickets")
def get_tickets():
    return [{"id": 1, "title": "Первая заявка", "status": "new"}]
