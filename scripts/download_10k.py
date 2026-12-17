
import requests
from pathlib import Path

# SEC submissions API for Apple
submissions_url = (
    "https://data.sec.gov/submissions/CIK0000320193.json"
)

headers = {
    "User-Agent": "FinSight YourName your-email@example.com"
}

# Retrieve filing information
response = requests.get(
    submissions_url,
    headers=headers,
    timeout=30
)

response.raise_for_status()

data = response.json()

# Get recent filings
filings = data["filings"]["recent"]

# Find the latest 10-K
filing_index = None

for i, form in enumerate(filings["form"]):
    if form == "10-K":
        filing_index = i
        break

if filing_index is None:
    raise ValueError("No 10-K filing found.")

# Extract filing details
accession_number = filings["accessionNumber"][filing_index]
primary_document = filings["primaryDocument"][filing_index]
filing_date = filings["filingDate"][filing_index]

# SEC archive URL requires CIK without leading zeros
cik = str(data["cik"])

accession_clean = accession_number.replace("-", "")

document_url = (
    f"https://www.sec.gov/Archives/edgar/data/"
    f"{cik}/{accession_clean}/{primary_document}"
)

print("Downloading:", document_url)

# Download the actual report
document_response = requests.get(
    document_url,
    headers=headers,
    timeout=60
)

document_response.raise_for_status()

# Project root directory
project_root = Path(__file__).resolve().parents[1]

# Create output directory
output_dir = project_root / "data" / "raw" / "filings"
output_dir.mkdir(parents=True, exist_ok=True)

# Save the report
output_file = output_dir / f"apple_10k_{filing_date}.html"

output_file.write_bytes(document_response.content)

print("\nDownload successful!")
print("Filing date:", filing_date)
print("Saved to:", output_file)
print("File size:", round(output_file.stat().st_size / 1024, 2), "KB")
