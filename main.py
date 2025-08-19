from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def read_root():
    return ("message: Hellp FastAPI")

@app.get("/mul")
def multiply():
    return(2*4)
