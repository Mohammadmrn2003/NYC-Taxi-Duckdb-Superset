SECRET_KEY = 'Ly048vj1TXU9YSLTpOLl0wfY6EgNXCUv7VJiwoc5xZfJWlAsq1L2M+fV'

# Metadata DB must live in a dir the 'superset' user can write.
# '/app/superset' is the (root-owned) app source, so the stock default
# sqlite:////app/superset/superset.db fails with 'unable to open database file'.
# NOTE: this file (mounted at /app/pythonpath/superset_config.py) overrides the
# stock config — the SQLALCHEMY_DATABASE_URI env var is IGNORED by this image.
SQLALCHEMY_DATABASE_URI = 'sqlite:////app/superset_home/superset.db'
