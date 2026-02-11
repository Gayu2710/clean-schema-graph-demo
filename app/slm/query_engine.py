# app/slm/query_engine.py

"""
Small Language Model (SLM) layer.
Currently implemented as a lightweight rule-based summarizer.
Can be replaced later with an actual local SLM / LLM model.
"""


def summarize_schema(schema: dict) -> str:
    """
    Generate a short human-readable summary of the extracted database schema.
    """

    if not schema:
        return "No schema information available."

    tables = schema.get("tables", [])
    relationships = schema.get("relationships", [])

    lines = []

    lines.append("Schema Summary")
    lines.append("----------------")

    lines.append(f"Total tables detected: {len(tables)}")

    if tables:
        lines.append("")
        lines.append("Tables:")
        for t in tables:
            lines.append(f"- {t}")

    if relationships:
        lines.append("")
        lines.append("Relationships:")
        for r in relationships:
            lines.append(f"- {r}")

    return "\n".join(lines)

