@app.get("/")
def home():
    return {
        "message": "Welcome to Task Tracker API",
        "version": "1.0"
    }