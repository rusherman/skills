@app.get("/version")
def version():
    return {"version": os.environ["APP_VERSION"]}
