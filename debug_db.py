import os
import sys
import psycopg2
from urllib.parse import urlparse

# Manually load .env because we might not have python-dotenv loaded in this context if we just run python script
# But let's try to read the file directly to be sure
env_path = os.path.join(os.getcwd(), '.env')
if os.path.exists(env_path):
    print(f"Found .env at {env_path}")
    with open(env_path, 'r') as f:
        for line in f:
            if line.startswith('DATABASE_URL='):
                os.environ['DATABASE_URL'] = line.strip().split('=', 1)[1]
else:
    print("No .env file found!")

db_url = os.environ.get('DATABASE_URL')
if not db_url:
    print("DATABASE_URL not set in env!")
    sys.exit(1)

print(f"Testing connection to: {db_url.split('@')[-1]}") # Print only host/db part to be safe(ish)

try:
    conn = psycopg2.connect(db_url)
    print("SUCCESS: Connected to database!")
    conn.close()
except Exception as e:
    print(f"FAILURE: {repr(e)}")
    # checking for specific error codes if needed
