from fastapi import FastAPI, Request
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

# ! with query params

@app.get("/search")
def search_item(query:str):
    return {"search for",   query }

# ! with dynamic all query params

@app.get("/query")
def query_item(request:Request):
    queries = dict(request.query_params)
    return{"All queries": queries}
    