from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Pincode lookup API",
    description="Auto fill the city and state from Indian Pincode during checkout"
)

# endpoint
@app.get("/")
def root():
    return {"message":"Pincode lookup"}