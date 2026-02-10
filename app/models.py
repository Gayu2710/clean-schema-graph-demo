from pydantic import BaseModel, Field
from typing import List, Optional

class DatabaseConfig(BaseModel):
    host: str = Field(..., example="localhost")
    database: str = Field(..., example="postgres")
    user: str = Field(..., example="postgres")
    password: Optional[str] = Field(None, example="mypassword")

class SchemaResponse(BaseModel):
    tables: List[str]
    relationships: List[str]

class GraphSummary(BaseModel):
    nodes_count: int
    edges_count: int

class GraphExport(BaseModel):
    export_format: str
    data: dict

