from pyairtable import Api
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Read credentials
api_key = os.getenv("AIRTABLE_PAT")
base_id = os.getenv("AIRTABLE_BASE_ID")

print(f"🔍 Connecting to Airtable Base: {base_id}")

# Initialize API and get the table
api = Api(api_key)
table = api.table(base_id, "Table 1")

# Try to fetch records
records = table.all()

print(f"✅ Connection successful! Found {len(records)} records in Table 1.")
if records:
    print("First record example:")
    print(records[0])
else:
    print("Table is empty — ready to add data!")
