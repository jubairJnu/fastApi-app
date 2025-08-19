from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def read_root():
    return ("message: Hellp FastAPI")

@app.get("/mul")
def multiply():
    return(2*4)

# with path params

@app.get("/items/{item_id}")
def read_item(item_id:int):
    return {"item of":item_id}