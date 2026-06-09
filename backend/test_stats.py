import requests

# Login as admin
login_response = requests.post("http://localhost:8000/api/auth/login", json={
    "email": "admin@mca.gov.in",
    "password": "Admin@123"
})

if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test stats endpoint
    response = requests.get(
        "http://localhost:8000/api/stats/dashboard",
        headers=headers
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("\nDashboard Stats:")
        print(f"  Total Consultations: {data.get('total_consultations')}")
        print(f"  Active Consultations: {data.get('active_consultations')}")
        print(f"  Pending Analysis: {data.get('pending_analysis')}")
        print(f"  Total Comments: {data.get('total_comments')}")
        print(f"\nSentiment Breakdown:")
        sentiment = data.get('sentiment_breakdown', {})
        print(f"  Positive: {sentiment.get('Positive', 0)}")
        print(f"  Neutral: {sentiment.get('Neutral', 0)}")
        print(f"  Negative: {sentiment.get('Negative', 0)}")
    else:
        print(f"Error: {response.text}")
else:
    print(f"Login failed: {login_response.status_code} - {login_response.text}")
