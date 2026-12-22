
# Use the official Apache Superset image
FROM docker.arvancloud.ir/apache/superset:latest

# Set Superset home directory
ENV SUPERSET_HOME=/app/superset_home

# Install DuckDB dependencies in Superset's virtual environment
USER root

RUN /app/.venv/bin/python -m ensurepip --upgrade \
    && /app/.venv/bin/python -m pip install --no-cache-dir \
    "duckdb>=1.5" duckdb-engine

# Configure timezone
ENV TZ=Asia/Tehran

RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime \
    && echo $TZ > /etc/timezone

# Copy Superset configuration
COPY superset_config.py /app/pythonpath/superset_config.py

# Switch to the Superset user
USER superset

# Expose Superset port
EXPOSE 8088

# Start the Superset application
CMD ["gunicorn", "--bind", "0.0.0.0:8088", "--workers", "1", "--timeout", "60", "--limit-request-line", "0", "--limit-request-field_size", "0", "superset.app:create_app()"]
