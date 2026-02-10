from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import ui_api, graph_api

app = FastAPI(title="Database Schema → Graph Map Generator", version="1.0.0")

app.add_middleware( 
CORSMiddleware, 
allow_origins=["http://localhost:5500"], 
allow_credentials=True, 
allow_methods=["*"], 
allow_headers=["*"],
 )

app.include_router(ui_api.router, tags=["Schema"])
app.include_router(graph_api.router, tags=["Graph"])

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "Welcome to the Schema → Graph Map Generator API"}

