# Use the official Apache Superset image as the base
FROM docker.arvancloud.ir/apache/superset:latest


# Set environment variables
ENV SUPERSET_HOME=/app/superset_home


# Install dependencies for ClickHouse integration
USER root

# Install the duckdb engine INTO the app venv (/app/.venv), which is what
# gunicorn/superset actually run with. NOTE: bare `pip` here resolves to
# /usr/local/bin/pip (system python) and is invisible to the app — verified
# 2026-09-10 (ModuleNotFoundError: No module named 'duckdb_engine').
# The venv ships without pip, so bootstrap it first.
RUN /app/.venv/bin/python -m ensurepip --upgrade && /app/.venv/bin/python -m pip install --no-cache-dir "duckdb>=1.5" duckdb-engine

# Set environment variables
ENV SUPERSET_HOME=/app/superset
ENV TZ=Asia/Tehran
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

# Copy any configuration or initialization scripts
COPY superset_config.py /app/pythonpath/superset_config.py

# Switch back to the default user
USER superset

# Expose the default port
EXPOSE 8088

# Set the entrypoint to start the Superset server
CMD ["gunicorn", "--bind", "0.0.0.0:8088", "--workers", "1", "--timeout", "60", "--limit-request-line", "0", "--limit-request-field_size", "0", "superset.app:create_app()"]

