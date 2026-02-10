from neo4j import GraphDatabase
from app.core.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

# Initialize Neo4j driver (replace with your credentials)
driver = GraphDatabase.driver( NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

# ------------------- Schema Push -------------------
def push_schema(schema):
    """Push schema nodes and relationships into Neo4j."""
    with driver.session() as session:
        # Add tables
        for table in schema.get("tables", []):
            session.run("MERGE (t:Table {name: $name})", name=table)

        # Add relationships (e.g., foreign keys)
        for rel in schema.get("relationships", []):
            # You may need to adjust this depending on your schema structure
            session.run(
                "MERGE (r:Relationship {description: $desc})",
                desc=rel
            )

# ------------------- Graph Fetch -------------------
def create_graph():
    """
    Fetch all nodes and relationships from Neo4j
    in vis-network format with unique IDs.
    """
    with driver.session() as session:
        # Fetch nodes with unique Neo4j internal ID
        node_result = session.run(
            "MATCH (n) RETURN id(n) AS uid, n.name AS name, labels(n) AS labels"
        )
        nodes = [
            {
                "id": record["uid"],           # unique for vis-network
                "label": record["name"],       # readable label
                "type": "table" if "Table" in record["labels"] else "column"
            }
            for record in node_result
        ]

        # Fetch edges using Neo4j IDs
        edge_result = session.run(
            "MATCH (n)-[r]->(m) RETURN id(n) AS from_id, id(m) AS to_id, type(r) AS relation"
        )
        edges = [
            {"from": record["from_id"], "to": record["to_id"], "arrows": "to"}
            for record in edge_result
        ]

        return {"nodes": nodes, "edges": edges}

# ------------------- Graph Summary -------------------
def fetch_summary():
    """Return counts of nodes and relationships."""
    with driver.session() as session:
        nodes = session.run("MATCH (n) RETURN count(n) AS nodes").single()["nodes"]
        rels = session.run("MATCH ()-[r]->() RETURN count(r) AS rels").single()["rels"]
        return {"nodes_count": nodes, "edges_count": rels}

# ------------------- Graph Export -------------------
def export_graph():
    """Export graph as JSON structure."""
    with driver.session() as session:
        nodes = [
            {"id": record["uid"], "name": record["name"]}
            for record in session.run("MATCH (n) RETURN id(n) AS uid, n.name AS name")
        ]
        edges = [
            {"source": record["from_id"], "target": record["to_id"]}
            for record in session.run(
                "MATCH (n)-[r]->(m) RETURN id(n) AS from_id, id(m) AS to_id"
            )
        ]
        return {"export_format": "JSON", "data": {"nodes": nodes, "edges": edges}}
