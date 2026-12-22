# NYC Yellow Taxi Big Data Analytics

This project focuses on analyzing large-scale NYC Yellow Taxi trip data using modern data engineering and analytics tools. Raw trip records are processed and analyzed using **DuckDB**, exploratory data analysis is performed with **Python and Jupyter Notebook**, and analytical results are visualized through interactive dashboards built with **Apache Superset**.

The main objective is to establish an end-to-end analytical workflow, covering data acquisition, processing, storage, exploratory analysis, SQL querying, visualization, and dashboard development.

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
- [Data Analysis with Jupyter Notebook](#data-analysis-with-jupyter-notebook)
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
2. **Data Processing and Storage:** DuckDB for reading, integrating, and storing large datasets.
3. **Exploratory Data Analysis:** Python, SQL, and Jupyter Notebook for extracting analytical insights.
4. **Data Visualization:** Matplotlib for creating analytical charts.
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
 Python Data Processing
          |
          v
   DuckDB Database
          |
          +----------------------+
          |                      |
          v                      v
 Jupyter Notebook          Apache Superset
 (Python / SQL)            (SQL / Datasets)
          |                      |
          v                      v
 Exploratory Analysis      Interactive Charts
          |                      |
          v                      v
 Analytical Results       Dashboards
```

---

## Project Objectives

The main objectives of this project include:

- Processing large-scale NYC Yellow Taxi trip datasets.
- Reading and integrating Parquet files using DuckDB.
- Examining data structures, record counts, and date ranges.
- Analyzing trip volumes and temporal demand patterns.
- Investigating the relationship between passenger count and fare amounts.
- Analyzing trip distances, fares, tips, and total amounts.
- Examining payment methods and geographical trip distributions.
- Using SQL and DuckDB Relational API for analytical queries.
- Creating analytical visualizations using Python and Matplotlib.
- Developing interactive dashboards with Apache Superset.
- Establishing a reproducible data preparation and analysis workflow.

---

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| DuckDB | Analytical database and SQL execution |
| Parquet | Columnar and compressed data storage |
| Jupyter Notebook | Exploratory data analysis |
| pandas | Data manipulation and processing |
| Matplotlib | Data visualization |
| Apache Superset | Interactive charts and dashboards |
| Docker | Containerized application environment |
| Docker Compose | Service orchestration |
| SQLAlchemy | Database connectivity |

---

## Repository Structure

The repository contains the following files and directories:

```text
MohammadMahdiRezaiianBigDataProject/
│
├── duckdb_taxi_analysis.ipynb
│
├── README.md
│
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

### File Descriptions

| File or Directory | Description |
|---|---|
| `duckdb_taxi_analysis.ipynb` | Main notebook for taxi trip data analysis |
| `README.md` | Project documentation and setup instructions |
| `requirements.txt` | Python dependencies |
| `Dashboard/` | Dashboard screenshots |
| `Dashboard_1.png` | First analytical dashboard screenshot |
| `Dashboard_2.png` | Second analytical dashboard screenshot |
| `scripts/` | Data preparation and processing scripts |
| `generate_duckdb_datafile.py` | Script for generating the DuckDB database |
| `superset-workshop/` | Apache Superset configuration and deployment files |
| `Dockerfile` | Custom Superset image configuration |
| `docker-compose.yml` | Docker Compose service configuration |
| `superset_config.py` | Custom Apache Superset configuration |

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

Therefore, the repository contains the processing scripts, analysis notebook, environment configuration files, documentation, and dashboard screenshots. Large datasets must be downloaded or generated separately.

### Files Excluded from the Repository

The following files and directories are used locally but are not uploaded to Git:

| File or Directory | Purpose |
|---|---|
| `data/` | Stores the DuckDB database |
| `trip_data.duckdb` | Main analytical database |
| `yellow_tripdata_*.parquet` | Raw monthly trip data |

Suggested local data structure:

```text
Project/
│
├── data/
│   └── trip_data.duckdb
│
├── scripts/
│   ├── generate_duckdb_datafile.py
│   └── data/
│       ├── yellow_tripdata_2025-01.parquet
│       ├── yellow_tripdata_2025-02.parquet
│       └── ...
│
└── ...
```

**Note:** The actual input and output paths must match the configuration defined in `generate_duckdb_datafile.py`.

---

## Prerequisites

The following tools are required to run the project:

- Python 3.12 or a compatible version.
- Jupyter Notebook.
- VS Code (optional).
- Docker Desktop.
- Docker Compose.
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
cd MohammadMahdiRezaiianBigDataProject
```

### Step 2: Download the Data

Download the required Parquet files from the official NYC TLC data source.

Place the files in the directory expected by the data preparation script.

### Step 3: Install Dependencies

```cmd
py -3.12 -m pip install -r requirements.txt
```

### Step 4: Generate the Database

After placing the Parquet files in the appropriate directory, execute:

```cmd
py -3.12 scripts\generate_duckdb_datafile.py
```

This script generates the DuckDB database from the raw trip data.

The expected output is `trip_data.duckdb`, which is used in subsequent analysis and reporting stages.

---

## DuckDB Database Creation

DuckDB is used as the analytical database for processing large-scale trip data.

The main database components are:

- Database: `trip_data.duckdb`
- Schema: `main`
- Table: `yellow_taxi`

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

### Database Validation

The following Python code can be used to verify the database:

```python
import duckdb  # Import DuckDB

con = duckdb.connect("data/trip_data.duckdb", read_only=True)  # Connect to the database

total_trips = con.execute(
    "SELECT COUNT(*) FROM yellow_taxi"
).fetchone()[0]  # Count all trip records

print(f"Total trips: {total_trips:,}")  # Display the total number of trips

con.close()  # Close the database connection
```

---

## Data Analysis with Jupyter Notebook

The `duckdb_taxi_analysis.ipynb` file is the main notebook for exploratory data analysis.

It combines Python, SQL, DuckDB, and data analysis libraries to investigate taxi trip records.

The main analytical areas include:

1. Examining data structure and quality.
2. Calculating the total number of trips.
3. Investigating the available date range.
4. Analyzing trip volumes over time.
5. Examining average fares by passenger count.
6. Analyzing trip distances and fare amounts.
7. Investigating payment methods.
8. Identifying high-demand pickup locations.
9. Examining fare distributions.
10. Using DuckDB Relational API for data analysis.

### Running the Notebook

1. Open `duckdb_taxi_analysis.ipynb` in VS Code or Jupyter Notebook.
2. Select the appropriate Python kernel.
3. Update the DuckDB database path according to your local environment.
4. Execute the notebook cells sequentially.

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

After successful startup, access the Superset web interface at:

[http://127.0.0.1:8088](http://127.0.0.1:8088)

### Important: Database Connectivity

Since the DuckDB database is not included in the Git repository, it must be generated locally before connecting Superset.

The database file must also be mounted into the Docker container using a volume.

For example, if the local `data` directory is mounted to `/app/data` inside the container, the database path from Superset's perspective will be:

```text
/app/data/trip_data.duckdb
```

The DuckDB connection URI will be:

```text
duckdb:////app/data/trip_data.duckdb
```

A compatible DuckDB driver must also be installed inside the Superset container.

---

## Connecting Superset to DuckDB

After starting Superset, follow these steps to establish the database connection:

1. Log in to the Superset interface.
2. Navigate to Database Connections.
3. Create a new database connection.
4. Select DuckDB as the database type.
5. Enter the database connection URI.
6. Click Test Connection.
7. Select the `main` schema.
8. Register the `yellow_taxi` table as a Dataset.

Once connected, SQL Lab can be used to execute analytical queries.

Example:

```sql
SELECT
    COUNT(*) AS total_trips,
    ROUND(AVG(fare_amount), 2) AS avg_fare,
    ROUND(AVG(trip_distance), 2) AS avg_distance
FROM yellow_taxi;
```

---

## Analytical Dashboards

One of the main deliverables of this project is the development of interactive dashboards using Apache Superset.

The dashboards are designed to present key performance indicators (KPIs), explore trip patterns, and provide an analytical overview of the dataset.

Screenshots of the completed dashboards are stored in the `Dashboard` directory.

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

Example SQL query for checking the record count and date range:

```sql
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
- Users must download the raw data and generate the database separately to run the complete project.
- Dashboard screenshots are included to demonstrate the final visualization results.
- Running Apache Superset is required to access the interactive dashboards.
- Local file paths must match the configurations in the processing script and Docker Compose files.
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
