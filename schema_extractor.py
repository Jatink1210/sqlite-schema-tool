import sqlite3
import os

def extract_schema(db_path):
    """
    Extract schema information from SQLite database

    Args:
        db_path: Path to SQLite database file
        
    Returns:
        dict: Schema information containing tables, columns, and foreign keys
    """
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    schema = {}
    
    try:
        # Get all user tables (exclude SQLite system tables)
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
        tables = [t[0] for t in cursor.fetchall()]
        
        if not tables:
            raise ValueError("No user tables found in database")
        
        print(f"Found {len(tables)} tables: {', '.join(tables)}")
        
        for table in tables:
            # Always quote table names to handle special characters/hyphens
            quoted_table = f'"{table}"'
            # Get column information
            cursor.execute(f'PRAGMA table_info({quoted_table});')
            columns = cursor.fetchall()
            
            # Get foreign key information
            cursor.execute(f'PRAGMA foreign_key_list({quoted_table});')
            fkeys = cursor.fetchall()
            
            schema[table] = {
                "columns": [
                    {
                        "name": col[1],
                        "type": col[2],
                        "pk": bool(col[5])  # Primary key flag
                    }
                    for col in columns
                ],
                "foreign_keys": [
                    {
                        "column": fk[3],
                        "ref_table": fk[2],
                        "ref_column": fk[4]
                    }
                    for fk in fkeys
                ]
            }
    
    finally:
        conn.close()
    
    return schema
