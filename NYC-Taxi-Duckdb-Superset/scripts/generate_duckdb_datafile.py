
import duckdb
from pathlib import Path

# Set project root directory
ROOT = Path(__file__).resolve().parent.parent

# Set Parquet and database directories
PARQUET_DIR = ROOT / "data"
DATA_DIR = ROOT / "data"

# Create database directory if it does not exist
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Find all 2025 Parquet files
parquet_files = sorted(
    PARQUET_DIR.glob("yellow_tripdata_2025-*.parquet")
)

# Check whether Parquet files exist
if not parquet_files:
    raise FileNotFoundError(
        f"No 2025 Parquet files found in: {PARQUET_DIR}"
    )

# Connect to DuckDB database
db_path = DATA_DIR / "trip_data.duckdb"
conn = duckdb.connect(str(db_path))

# Build Parquet file list for SQL query
files_sql = ", ".join(
    f"'{file.as_posix()}'" for file in parquet_files
)

# Load all 2025 Parquet files into yellow_taxi table
conn.execute(f"""
    CREATE OR REPLACE TABLE yellow_taxi AS
    SELECT *
    FROM read_parquet([{files_sql}])
""")

# Calculate total number of trips
total_trips = conn.execute(
    "SELECT COUNT(*) FROM yellow_taxi"
).fetchone()[0]

# Display loading results
print("Parquet files loaded:", len(parquet_files))
print("Total trips:", f"{total_trips:,}")

# Display table structure
print("\nTable structure:")
print(conn.execute("DESCRIBE yellow_taxi").fetchdf())

# Close database connection
conn.close()

# Display database location
print("\nDatabase created successfully.")
print("Database location:", db_path)
