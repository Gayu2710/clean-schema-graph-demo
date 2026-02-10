from fastapi import APIRouter, HTTPException
from app.graph.neo4j_client import create_graph, fetch_summary, export_graph
from app.models import GraphSummary, GraphExport

router = APIRouter()

@router.post(
    "/graph/create",
    responses={
        200: {
            "description": "Graph created",
            "content": {
                "application/json": {
                    "example": {
                        "message": "Graph created",
                        "graph": {
                            "edges": [
                                {"source": "users", "relation": "RELATES_TO", "target": "orders"}
                            ]
                        }
                    }
                }
            },
        }
    },
)
def create_graph_endpoint():
    try:
        graph = create_graph()
        return {"message": "Graph created", "graph": graph}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get(
    "/graph/summary",
    response_model=GraphSummary,
    responses={
        200: {
            "description": "Graph summary",
            "content": {
                "application/json": {
                    "example": {"nodes_count": 2, "edges_count": 1}
                }
            },
        }
    },
)
def graph_summary():
    try:
        summary = fetch_summary()
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get(
    "/graph/export",
    response_model=GraphExport,
    responses={
        200: {
            "description": "Graph export",
            "content": {
                "application/json": {
                    "example": {
                        "export_format": "JSON",
                        "data": {
                            "nodes": ["users", "orders"],
                            "edges": [{"source": "users", "target": "orders"}]
                        }
                    }
                }
            },
        }
    },
)
def graph_export():
    try:
        export = export_graph()
        return export
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

