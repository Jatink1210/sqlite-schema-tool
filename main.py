import sys
from schema_extractor import extract_schema
from schema_visualizer import create_erds
from schema_exporter import export_pdf

def main(db_path, output_path, chunk_size=10):
    """
    Main function to generate schema documentation from SQLite database

    Args:
        db_path: Path to SQLite database file
        output_path: Path for output PDF file
        chunk_size: Number of tables per ERD page (default: 10)
    """
    print(f"Extracting schema from: {db_path}")
    schema = extract_schema(db_path)

    print(f"Creating ERDs with chunk size: {chunk_size}")
    erd_images, index_map = create_erds(schema, db_path.replace(".db", "_erd"), chunk_size)

    print(f"Exporting PDF to: {output_path}")
    export_pdf(schema, erd_images, index_map, output_path)

    print(f"Multi-page ERD schema exported successfully: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <database_file> [chunk_size]")
        print("Example: python main.py sample_dbs/mydata.db 12")
        sys.exit(1)

    db_file = sys.argv[1]
    chunk_size = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    output_file = db_file.replace(".db", "_schema.pdf")

    try:
        main(db_file, output_file, chunk_size)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
