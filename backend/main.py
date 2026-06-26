from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# print('hello')
origins = [
    "http://localhost:3000",  # Common local development port (e.g., React)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # Allows requests from specified origins
    allow_credentials=True,           # Allows cookies and authentication headers
    allow_methods=["*"],    # Allows specific HTTP methods (or ["*"] for all)
    allow_headers=["*"],              # Allows all request headers
)

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: str = Form(...)):
    import json
    # print("received: ",json.loads(pipeline))
    return {'status': 'parsed'}
