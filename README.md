# NYC Yellow Taxi Big Data Analytics

This project focuses on analyzing large-scale NYC Yellow Taxi trip data using modern data engineering and analytics tools.

Raw trip records are processed and stored using **Python and DuckDB**. SQL is used to perform analytical queries, while **Apache Superset** provides interactive data visualization and dashboard development.

The main objective is to establish an end-to-end analytical workflow covering data acquisition, processing, storage, SQL querying, data validation, visualization, and dashboard development.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Technologies and Tools](#technologies-and-tools)
- [Repository Structure](#repository-structure)
- [Data and Data Management](#data-and-data-management)
- [Prerequisites](#prerequisites)
- [Getting Started](#getting-started)
- [DuckDB Database Creation](#duckdb-database-creation)
- [Data Analysis](#data-analysis)
- [Apache Superset Setup](#apache-superset-setup)
- [Connecting Superset to DuckDB](#connecting-superset-to-duckdb)
- [Analytical Dashboards](#analytical-dashboards)
- [Data Validation](#data-validation)
- [Project Considerations](#project-considerations)
- [References](#references)

---

## Project Overview

The project consists of several main components:

1. **Raw Data:** Monthly NYC Yellow Taxi trip records stored in Parquet format.
2. **Data Processing:** Python scripts for discovering and processing Parquet files.
3. **Data Storage:** DuckDB for integrating and storing large datasets.
4. **Data Analysis:** SQL queries and Python for extracting analytical insights.
5. **Business Intelligence:** Apache Superset for developing interactive charts and dashboards.
6. **Deployment:** Docker and Docker Compose for running the Superset environment.

### Data Processing Workflow

```text
NYC TLC Trip Record Data
          |
          v
     Parquet Files
          |
          v
   Python Processing
          |
          v
     DuckDB Database
          |
          v
     SQL Analytics
          |
          v
    Apache Superset
          |
          v
  Interactive Charts
          |
          v
      Dashboards
```

---

## Project Objectives

The main objectives of this project include:

- Processing large-scale NYC Yellow Taxi trip datasets.
- Reading and integrating Parquet files using DuckDB.
- Automating database generation with Python.
- Examining data structures, record counts, and date ranges.
- Analyzing trip volumes and temporal demand patterns.
- Investigating the relationship between passenger count and fare amounts.
- Analyzing trip distances, fares, tips, and total amounts.
- Examining payment methods and geographical trip distributions.
- Performing analytical queries using SQL and DuckDB.
- Developing interactive dashboards with Apache Superset.
- Establishing a reproducible data preparation and analysis workflow.

---

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| DuckDB | Analytical database and SQL execution |
| Parquet | Columnar and compressed data storage |
| pandas | Data manipulation and processing |
| Apache Superset | Interactive charts and dashboards |
| Docker | Containerized application environment |
| Docker Compose | Service orchestration |
| SQLAlchemy | Database connectivity |
| Matplotlib | Data visualization |

---

## Repository Structure

The repository contains the following files and directories:

```text
nyc-yellow-taxi-big-data-analytics/
│
├── README.md
├── requirements.txt
│
├── Dashboard/
│   ├── Dashboard_1.png
│   └── Dashboard_2.png
│
├── scripts/
│   └── generate_duckdb_datafile.py
│
└── superset-workshop/
    ├── docker-compose.yml
    ├── Dockerfile
    └── superset_config.py
```

### Local Data Structure

The following directory is created and maintained locally. It is excluded from Git because of the large file sizes.

```text
nyc-yellow-taxi-big-data-analytics/
│
├── data/
│   ├── yellow_tripdata_2025-01.parquet
│   ├── yellow_tripdata_2025-02.parquet
│   ├── yellow_tripdata_2025-03.parquet
│   ├── ...
│   └── trip_data.duckdb
│
└── ...
```

### File Descriptions

| File or Directory | Description |
|---|---|
| `README.md` | Project documentation |
| `requirements.txt` | Python dependencies |
| `Dashboard/` | Dashboard screenshots |
| `Dashboard_1.png` | First analytical dashboard |
| `Dashboard_2.png` | Second analytical dashboard |
| `scripts/` | Data preparation scripts |
| `generate_duckdb_datafile.py` | Generates the DuckDB database from Parquet files |
| `superset-workshop/` | Superset configuration and deployment files |
| `Dockerfile` | Custom Superset image configuration |
| `docker-compose.yml` | Docker Compose service configuration |
| `superset_config.py` | Custom Superset configuration |

---

## Data and Data Management

### Data Source

The project uses the publicly available **NYC TLC Trip Record Data** dataset.

This dataset contains recorded information about New York City taxi trips and is published periodically, primarily in monthly Parquet files.

Official data source:

[NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

### Why Are the Data Files Not Included in Git?

Due to their large size, raw Parquet files and the generated DuckDB database are not included in this Git repository.

This approach prevents unnecessary repository growth and makes the source code and project configuration easier to access and maintain.

The repository contains the processing scripts, configuration files, documentation, and dashboard screenshots. Large datasets must be downloaded separately.

### Files Excluded from the Repository

| File or Directory | Purpose |
|---|---|
| `data/` | Stores raw Parquet files and the DuckDB database |
| `trip_data.duckdb` | Main analytical database |
| `yellow_tripdata_*.parquet` | Raw monthly taxi trip records |

---

## Prerequisites

The following tools are required to run the project:

- Python 3.12 or a compatible version.
- Docker Desktop.
- Docker Compose.
- Git.
- Sufficient disk space for Parquet files and the DuckDB database.

### Install Dependencies

After cloning the repository, navigate to the project directory and run the following command in Windows CMD:

```cmd
py -3.12 -m pip install -r requirements.txt
```

This command installs the required Python packages.

---

## Getting Started

### Step 1: Clone the Repository

Clone the project from GitHub:

```cmd
git clone <REPOSITORY_URL>
```

Replace `<REPOSITORY_URL>` with the actual repository URL.

Navigate to the project directory:

```cmd
cd nyc-yellow-taxi-big-data-analytics
```

### Step 2: Download the Data

Download the required monthly Parquet files from the official NYC TLC data source.

Place all input files inside the project's `data/` directory.

The expected file naming format is:

```text
yellow_tripdata_2025-01.parquet
yellow_tripdata_2025-02.parquet
yellow_tripdata_2025-03.parquet
...
```

### Step 3: Install Dependencies

```cmd
py -3.12 -m pip install -r requirements.txt
```

### Step 4: Generate the DuckDB Database

After placing the Parquet files in the `data/` directory, execute the following command:

```cmd
py -3.12 scripts\generate_duckdb_datafile.py
```

The Python script automatically:

1. Identifies the project root directory.
2. Locates the available 2025 Parquet files.
3. Connects to the DuckDB database.
4. Reads and integrates the Parquet files.
5. Creates or replaces the `yellow_taxi` table.
6. Calculates the total number of records.
7. Displays the table structure.
8. Closes the database connection.

The generated database is:

```text
data/trip_data.duckdb
```

---

## DuckDB Database Creation

DuckDB is used as the analytical database for processing large-scale taxi trip records.

### Database Configuration

| Property | Value |
|---|---|
| Database | `trip_data.duckdb` |
| Schema | `main` |
| Table | `yellow_taxi` |
| Input Format | Parquet |
| Database Engine | DuckDB |

### Main Dataset Columns

| Column | Description |
|---|---|
| `tpep_pickup_datetime` | Passenger pickup timestamp |
| `tpep_dropoff_datetime` | Passenger drop-off timestamp |
| `passenger_count` | Number of passengers |
| `trip_distance` | Trip distance |
| `fare_amount` | Base trip fare |
| `tip_amount` | Tip amount |
| `total_amount` | Total trip amount |
| `payment_type` | Payment method |
| `PULocationID` | Pickup location ID |
| `DOLocationID` | Drop-off location ID |

---

## Data Analysis

The project uses Python and DuckDB SQL to perform analytical operations on the taxi trip dataset.

The main analytical areas include:

1. Examining data structure and quality.
2. Calculating the total number of trips.
3. Investigating the available date range.
4. Analyzing daily and monthly trip volumes.
5. Examining average fares by passenger count.
6. Analyzing trip distances and fare amounts.
7. Investigating payment methods.
8. Identifying high-demand pickup locations.
9. Examining fare and tip distributions.
10. Calculating key analytical metrics using SQL.

### Example: Database Validation with Python

The following code verifies that the database has been created successfully and contains trip records.

```python
import duckdb  # Import DuckDB

# Connect to the existing database in read-only mode
con = duckdb.connect("data/trip_data.duckdb", read_only=True)

# Calculate the total number of trips
total_trips = con.execute(
    "SELECT COUNT(*) FROM yellow_taxi"
).fetchone()[0]

# Display the total number of trips
print(f"Total trips: {total_trips:,}")

# Close the database connection
con.close()
```

### Example: Analytical SQL Query

```sql
-- Calculate the total number of trips and average fare and distance
SELECT
    COUNT(*) AS total_trips,
    ROUND(AVG(fare_amount), 2) AS avg_fare,
    ROUND(AVG(trip_distance), 2) AS avg_distance
FROM yellow_taxi;
```

---

## Apache Superset Setup

Apache Superset is used to develop interactive analytical dashboards.

In this project, Superset runs inside Docker to provide an isolated environment for dashboard development and database connectivity.

The related configuration files are located in:

```text
superset-workshop/
├── docker-compose.yml
├── Dockerfile
└── superset_config.py
```

### Build and Start the Service

Navigate to the `superset-workshop` directory:

```cmd
cd superset-workshop
```

Build the Docker image and start the service:

```cmd
docker compose up --build -d
```

Check the service status:

```cmd
docker compose ps
```

View the service logs:

```cmd
docker compose logs -f superset
```

After successful startup, access the Superset web interface:

[http://127.0.0.1:8088](http://127.0.0.1:8088)

---

## Connecting Superset to DuckDB

Since the DuckDB database is not included in the Git repository, it must be generated locally before connecting Superset.

The local `data/` directory must be mounted into the Docker container.

In the current Docker Compose configuration, the local data directory is mounted to:

```text
/data
```

Therefore, the database path from Superset's perspective is:

```text
/data/trip_data.duckdb
```

### DuckDB Connection URI

Use the following connection URI when configuring the database in Superset:

```text
duckdb:////data/trip_data.duckdb
```

A compatible DuckDB driver must also be installed inside the Superset container.

### Database Connection Steps

1. Log in to the Superset interface.
2. Navigate to Database Connections.
3. Create a new database connection.
4. Select DuckDB as the database type.
5. Enter the DuckDB connection URI.
6. Click Test Connection.
7. Select the `main` schema.
8. Register the `yellow_taxi` table as a Dataset.

Once connected, SQL Lab can be used to execute analytical queries.

### Example SQL Query

```sql
-- Calculate basic taxi trip metrics
SELECT
    COUNT(*) AS total_trips,
    ROUND(AVG(fare_amount), 2) AS avg_fare,
    ROUND(AVG(trip_distance), 2) AS avg_distance,
    ROUND(SUM(tip_amount), 2) AS total_tips
FROM yellow_taxi;
```

---

## Analytical Dashboards

One of the main deliverables of this project is the development of interactive dashboards using Apache Superset.

The dashboards are designed to present key performance indicators (KPIs), explore trip patterns, and provide an analytical overview of the dataset.

Screenshots of the completed dashboards are stored in the `Dashboard/` directory.

### Dashboard 1

![Dashboard 1](NYC-Taxi-Duckdb-Superset/Dashboard/Dashboard_1.png)

**Figure 1: Dashboard 1**

The first dashboard provides an overview of key taxi trip indicators and analytical results.

### Dashboard 2

![Dashboard 2](NYC-Taxi-Duckdb-Superset/Dashboard/Dashboard_2.png)

**Figure 2: Dashboard 2**

The second dashboard presents additional visual analyses and indicators related to taxi trip data.

> The images above are static screenshots included for documentation and presentation purposes. The interactive dashboards can be accessed locally by running Apache Superset.

---

## Data Validation

To ensure the reliability of analytical results, the dataset should be examined from several perspectives:

- Total number of records in the `yellow_taxi` table.
- Minimum and maximum trip timestamps.
- Missing values in important columns.
- Unusual values in fare and distance columns.
- Consistency of column data types.
- Comparison of DuckDB query results with the values displayed in Superset.

### Example SQL Query

```sql
-- Check the record count and available date range
SELECT
    COUNT(*) AS total_trips,
    MIN(tpep_pickup_datetime) AS earliest_date,
    MAX(tpep_pickup_datetime) AS latest_date
FROM yellow_taxi;
```

---

## Project Considerations

- Large Parquet files are not included in the Git repository.
- The generated `trip_data.duckdb` database is also excluded due to its large size.
- Users must download the raw data and generate the database separately.
- The Python processing script expects 2025 Parquet files inside the root `data/` directory.
- Dashboard screenshots are included to demonstrate the final visualization results.
- Running Apache Superset is required to access the interactive dashboards.
- Docker volume paths must match the local project configuration.
- The DuckDB connection URI must match the database location inside the container.
- Analytical results depend on the downloaded dataset version and available date range.
- Raw data may contain NULL, zero, or unusual values; appropriate filtering and validation are necessary.
- `fare_amount` and `total_amount` represent different financial metrics and should not be interpreted interchangeably.

---

## References

- [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) — Official NYC taxi trip data.
- [DuckDB Documentation](https://duckdb.org/docs/) — DuckDB database documentation.
- [DuckDB Python API](https://duckdb.org/docs/stable/clients/python/overview) — Using DuckDB with Python.
- [Apache Superset Documentation](https://superset.apache.org/docs/intro) — Superset documentation.
- [Docker Compose Documentation](https://docs.docker.com/compose/) — Docker Compose documentation.
- [Pandas Documentation](https://pandas.pydata.org/docs/) — Data manipulation and analysis.
- [Matplotlib Documentation](https://matplotlib.org/stable/) — Data visualization.

---

**End of Project Documentation**
