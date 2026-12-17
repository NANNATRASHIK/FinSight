
import requests

# Apple's SEC submissions endpoint
url = "https://data.sec.gov/submissions/CIK0000320193.json"

# SEC requires a descriptive User-Agent
headers = {
    "User-Agent": "FinSight Rashik rashiknannat@gmail.com"
}

# Send request
response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

# Convert JSON response into Python dictionary
data = response.json()

# Company information
print("Company:", data["name"])
print("CIK:", data["cik"])

# Access recent filing information
recent_filings = data["filings"]["recent"]

# Find Apple's latest 5 annual reports (10-K)
print("\nLatest 10-K Filings:")

count = 0

for i, form in enumerate(recent_filings["form"]):

    if form == "10-K":

        filing_date = recent_filings["filingDate"][i]
        report_date = recent_filings["reportDate"][i]
        accession_number = recent_filings["accessionNumber"][i]
        document = recent_filings["primaryDocument"][i]

        print("\nFiling Date:", filing_date)
        print("Report Date:", report_date)
        print("Accession Number:", accession_number)
        print("Document:", document)

        count += 1

        if count == 5:
            break

print("\nTotal 10-K filings displayed:", count)
