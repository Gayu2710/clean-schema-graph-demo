from neo4j import GraphDatabase

import os

uri = os.getenv("NEO4J_URI")
user = os.getenv("NEO4J_USER")
password = os.getenv("NEO4J_PASSWORD")

# Do NOT add encrypted=True here
driver = GraphDatabase.driver(uri, auth=(user, password))

try:
    with driver.session() as session:
        # Simple test query
        result = session.run("RETURN 1 AS test")
        print("✅ Connection successful:", result.single())

        # Extra check: node and relationship counts
        nodes = session.run("MATCH (n) RETURN count(n) AS nodes").single()["nodes"]
        rels = session.run("MATCH ()-[r]->() RETURN count(r) AS rels").single()["rels"]
        print(f"Nodes: {nodes}, Relationships: {rels}")
except Exception as e:
    print("❌ Connection failed:", e)
finally:
    driver.close()

