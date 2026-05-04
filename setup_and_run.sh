#!/bin/bash

echo "SQLite Schema Tool - Unix/Linux/macOS Setup"
echo "==========================================="

echo
echo "Step 1: Installing Python dependencies..."
pip install -r requirements.txt

echo
echo "Step 2: Creating test database..."
python create_test_db.py

echo
echo "Step 3: Running schema tool on test database..."
python main.py sample_dbs/test.db

echo
echo "Setup complete! Check the generated PDF file."
