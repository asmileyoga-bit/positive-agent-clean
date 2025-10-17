from pyairtable import Api
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Airtable connection
api = Api(os.getenv("AIRTABLE_PAT"))
base_id = os.getenv("AIRTABLE_BASE_ID")

# Replace "Table 1" if your table has a different name
table = api.table(base_id, "Table 1")

# Create a sample record
record = table.create({
    "Name": "Positive Affirmation Test",
    "Notes": "Every sunrise brings new energy 🌞"
})

print("✅ Record created successfully:", record["id"])
