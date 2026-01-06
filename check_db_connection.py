import os
import sys
import django
from django.db import connections
from django.db.utils import OperationalError

# Setup Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

def check_db():
    db_conn = connections['default']
    try:
        print(f"Attempting to connect to: {db_conn.settings_dict['NAME']} on {db_conn.settings_dict['HOST']}:{db_conn.settings_dict['PORT']}")
        db_conn.cursor()
        print("SUCCESS: Database connection established!")
    except OperationalError as e:
        print(f"FAILURE: Could not connect. Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"FAILURE: Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    check_db()
