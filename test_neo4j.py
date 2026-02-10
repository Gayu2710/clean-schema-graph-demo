from neo4j import GraphDatabase

import os

uri = os.getenv("NEO4J_URI")
user = os.getenv("NEO4J_USER")
password = os.getenv("NEO4J_PASSWORD")

driver = GraphDatabase.driver("NEO4J_URI"), auth=("NEO4J_USER", "NEO4J_PASSWORD")
)

try:
    with driver.session() as session:
        # Simple test query
        result = session.run("RETURN 1 AS test")
        print("✅ Connection successful:", result.single())
except Exception as e:
    print("❌ Connection failed:", e)
finally:
    driver.close()

