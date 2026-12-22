
import os

# Load the secret key from an environment variable
SECRET_KEY = os.environ["SUPERSET_SECRET_KEY"]

# Store Superset metadata in a writable directory
SQLALCHEMY_DATABASE_URI = "sqlite:////app/superset_home/superset.db"
