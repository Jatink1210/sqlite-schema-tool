import graphviz
import os

def chunk_tables(schema, chunk_size=10):
    """
    Split tables into chunks for multi-page ERDs

    Args:
        schema: Schema dictionary
        chunk_size: Number of tables per chunk

    Yields:
        list: Chunks of table names
    """
    tables = list(schema.keys())
    for i in range(0, len(tables), chunk_size):
        yield tables[i:i+chunk_size]

def create_erds(schema, output_prefix, chunk_size=10):
    """
    Create Entity-Relationship Diagrams using Graphviz

    Args:
        schema: Schema dictionary
        output_prefix: Prefix for output files
        chunk_size: Number of tables per ERD page

    Returns:
        tuple: (list of image paths, index mapping of table to part number)
    """
    images = []
    index_map = {}

    print(f"Creating ERDs with {len(schema)} tables in chunks of {chunk_size}")

    for idx, group in enumerate(chunk_tables(schema, chunk_size), start=1):
        print(f"Creating ERD Part {idx} with tables: {', '.join(group)}")

        # Create Graphviz diagram
        dot = graphviz.Digraph(comment=f"Schema Part {idx}", format="png")
        dot.attr(rankdir="TB", fontsize="10", bgcolor="white")

        # Add tables to this part's index
        for table in group:
            index_map[table] = idx

            info = schema[table]

            # Create HTML table for the entity
            label = f"<<TABLE BORDER='0' CELLBORDER='1' CELLSPACING='0'>"
            label += f"<TR><TD BGCOLOR='lightgrey' ALIGN='CENTER' COLSPAN='2'><B>{table}</B></TD></TR>"

            for col in info["columns"]:
                # Bold primary key columns
                colname = f"<B>{col['name']}</B>" if col["pk"] else col["name"]
                label += f"<TR><TD>{colname}</TD><TD>{col['type']}</TD></TR>"

            label += "</TABLE>>"

            # Add node to diagram
            dot.node(table, label=label, shape="plaintext")

        # Add relationships (foreign keys)
        for table in group:
            for fk in schema[table]["foreign_keys"]:
                ref_table = fk["ref_table"]

                if ref_table in group:
                    # Internal relationship (solid line)
                    dot.edge(table, ref_table, 
                           label=f"{fk['column']} → {fk['ref_column']}", 
                           fontsize="8", color="black")
                else:
                    # External relationship (dashed line)
                    dot.edge(table, ref_table,
                           label=f"{fk['column']} → {ref_table}.{fk['ref_column']} (ext)",
                           style="dashed", fontsize="8", color="gray")

        # Render the diagram
        filename = f"{output_prefix}_part{idx}"
        try:
            dot.render(filename, cleanup=True)
            images.append(filename + ".png")
        except Exception as e:
            print(f"Warning: Could not render ERD Part {idx}: {e}")
            continue

    return images, index_map
