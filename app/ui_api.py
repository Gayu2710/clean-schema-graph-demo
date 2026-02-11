from fastapi import APIRouter, HTTPException

from app.db.schema_extractor import extract_schema
from app.graph.neo4j_client import push_schema, create_graph
from app.slm.query_engine import summarize_schema

router = APIRouter()


# -----------------------
# Health / root
# -----------------------

@router.get("/")
def root():
    return {"message": "Welcome to the Schema → Graph Map Generator API"}


# -----------------------
# Extract schema + push to Neo4j
# -----------------------

@router.post("/schema/push")
def push_schema_endpoint():
    """
    Extract schema from Postgres and push it to Neo4j.
    """
    try:
        schema = extract_schema()
        push_schema(schema)
        return {"message": "Schema pushed to Neo4j successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------
# Fetch graph for UI
# -----------------------

@router.get("/graph/create")
def create_graph_endpoint():
    """
    Fetch graph data from Neo4j for UI rendering.
    """
    try:
        graph = create_graph()
        return {"message": "Graph fetched", "graph": graph}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------
# Schema summary (SLM)
# -----------------------

@router.get("/schema/summary")
def get_schema_summary():
    """
    Generate schema summary using the SLM layer.
    """
    try:
        schema = extract_schema()
        summary = summarize_schema(schema)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

