# SQLite Schema Tool

Automatically generates STRING-like ERD schemas and schema reports from SQLite databases.

## Features

- Extracts tables, columns, primary keys, and foreign keys from SQLite databases
- Generates multi-page ERDs with dashed arrows for cross-part relationships
- Automatic index page showing tables and the ERD part/page they appear in
- Details section listing all tables and columns with PK/FK annotations
- Final notes section, similar to STRING v12.0 schema documentation

## Installation

### Prerequisites

1. **Python 3.7+** - Make sure Python is installed on your system
2. **Graphviz** - Required for generating ERD diagrams

#### Installing Graphviz

**Windows:**
1. Download Graphviz from: https://graphviz.org/download/
2. Install the MSI package
3. Add Graphviz to your PATH:
   - Add C:\\Program Files\\Graphviz\\bin to your system PATH
   - Or add C:\\Program Files (x86)\\Graphviz\\bin if you installed the 32-bit version

**macOS:**
```
brew install graphviz
```

**Linux (Ubuntu/Debian):**
```
sudo apt-get install graphviz graphviz-dev
```

**Linux (CentOS/RHEL):**
```
sudo yum install graphviz graphviz-devel
```

### Python Dependencies

Navigate to the project directory and install Python dependencies:

```
cd sqlite-schema-tool
pip install -r requirements.txt
```

## Usage

### Basic Usage

```
python main.py <database_file> [chunk_size]
```

### Examples

```
# Generate schema for a database with default chunk size (10 tables per ERD page)
python main.py sample_dbs/mydata.db

# Generate schema with custom chunk size (12 tables per ERD page)
python main.py sample_dbs/mydata.db 12

# Generate schema for database in different location
python main.py /path/to/your/database.db 8
```

### Parameters

- database_file: Path to your SQLite database file (.db extension)
- chunk_size: (Optional) Number of tables per ERD page. Default is 10

### Output

The tool generates a PDF file with the same name as your database but with _schema.pdf suffix:
- Input: mydata.db → Output: mydata_schema.pdf

## Project Structure

```
sqlite-schema-tool/
├── main.py                # Entry point
├── schema_extractor.py    # Extracts schema from SQLite
├── schema_visualizer.py   # Creates ERDs using Graphviz
├── schema_exporter.py     # Builds multi-page PDF with ERDs, index, notes
├── requirements.txt       # Python dependencies
├── sample_dbs/           # Folder for SQLite databases
├── output/               # Generated PDFs
└── README.md             # This file
```

## PDF Output Layout

1. Page 1 → Cover page with generation info
2. Page 2 → Index (table → Part + Page mapping)
3. Pages 3+ → ERDs (multi-page, dashed arrows for cross-part links)
4. After ERDs → Table details with columns and foreign keys
5. Final page → Notes and documentation

## Troubleshooting

### Common Issues

1. "dot: command not found" or similar Graphviz errors
   - Make sure Graphviz is properly installed and added to your PATH
   - Restart your terminal/command prompt after installation

2. "No module named reportlab" or similar import errors
   - Make sure you have installed the Python dependencies: pip install -r requirements.txt

3. "Database file not found"
   - Check that the path to your SQLite database file is correct
   - Make sure the file has a .db extension

4. "No user tables found in database"
   - The database might be empty or contain only system tables
   - Use SQLite browser to verify your database has user tables

## License

This project is provided as-is for database documentation purposes.
