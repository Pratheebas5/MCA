import requests

# Test the consultation API
consultation_id = 1
base_url = "http://localhost:8000/api"

# Get consultation details
response = requests.get(f"{base_url}/consultations/{consultation_id}")
print(f"Consultation Status: {response.status_code}")
if response.status_code == 200:
    data = response.json()
    print(f"Title: {data['title']}")
    print(f"Status: {data['status']}")
    print(f"Start: {data['start_date']}")
    print(f"End: {data['end_date']}")
    print(f"Total Comments: {data.get('total_comments', 'N/A')}")
else:
    print(response.text)
