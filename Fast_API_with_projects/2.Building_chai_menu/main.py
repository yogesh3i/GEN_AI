from fastapi import FastAPI

# create the app, the main app
app = FastAPI(
    title="Chai Point menu API",
    description="Read only menu API for Kiosk display and mobiel app."
)

# creating the routes
@app.get("/")
def root():
    return {"message":"Welcome ! to the chai point Menu API"}


