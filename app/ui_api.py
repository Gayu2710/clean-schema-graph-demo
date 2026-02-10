from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.db.schema_extractor import extract_schema
from app.graph.neo4j_client import push_schema, create_graph, fetch_summary, export_graph

router = APIRouter()

# Existing endpoints
@router.post("/schema/extract")
def extract_and_push():
    try:
        schema = extract_schema()
        push_schema(schema)
        return schema
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/graph/create")
def create_graph_endpoint():
    try:
        graph = create_graph()
        return {"message": "Graph created", "graph": graph}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/graph/summary")
def graph_summary():
    try:
        summary = fetch_summary()
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/graph/export")
def graph_export():
    try:
        export = export_graph()
        return export
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ui")
def serve_ui():
    return FileResponse("static/index.html")

# New endpoints
@router.post("/run")
def run_schema_extraction():
    """Extract schema from Postgres and push into Neo4j."""
    try:
        schema = extract_schema()
        push_schema(schema)
        return {"message": "Schema extracted and pushed", "schema": schema}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/graph_data")
def get_graph_data():
    """Fetch nodes and relationships for visualization."""
    try:
        graph = create_graph()
        return {"graph": graph}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
def health_check():
    """Simple health check endpoint."""
    return {"status": "ok"}

