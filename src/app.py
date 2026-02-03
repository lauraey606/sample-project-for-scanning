# Main application file
import os

# ISSUE: Hardcoded credentials (should be env vars)
DATABASE_URL = "postgresql://admin:password123@prod-db.company.com:5432/maindb"
API_KEY = "sk-live-abc123xyz789"

def connect_db():
    # Connect to database
    return DATABASE_URL

def get_api_key():
    return API_KEY

if __name__ == "__main__":
    print("Starting app...")
    print(f"DB: {connect_db()}")
