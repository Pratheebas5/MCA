import requests
import time

base_url = "http://localhost:8000/api"

# Login as admin
login_response = requests.post(f"{base_url}/auth/login", json={
    "email": "admin@mca.gov.in",
    "password": "Admin@123"
})

if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Trigger analysis for consultation #1
    print("Triggering AI analysis...")
    analysis_response = requests.post(
        f"{base_url}/consultations/1/analyze",
        headers=headers
    )
    print(f"Analysis trigger status: {analysis_response.status_code}")
    print(analysis_response.json())
    
    # Wait for analysis to complete
    print("\nWaiting for analysis to complete (10 seconds)...")
    time.sleep(10)
    
    # Get analysis results
    print("\nFetching analysis results...")
    results_response = requests.get(
        f"{base_url}/consultations/1/analysis",
        headers=headers
    )
    
    if results_response.status_code == 200:
        data = results_response.json()
        print("\n=== ANALYSIS RESULTS ===")
        print(f"\nStatus: {data.get('status')}")
        print(f"\nSentiment Counts:")
        print(f"  Positive: {data.get('sentiment_counts', {}).get('Positive', 0)}")
        print(f"  Neutral: {data.get('sentiment_counts', {}).get('Neutral', 0)}")
        print(f"  Negative: {data.get('sentiment_counts', {}).get('Negative', 0)}")
        print(f"\nExecutive Summary:")
        print(f"  {data.get('summary', 'N/A')[:200]}...")
        print(f"\nWord Cloud: {data.get('wordcloud_path', 'N/A')}")
        print(f"\nTop Keywords: {len(data.get('keyword_frequencies', []))} keywords found")
    else:
        print(f"Error fetching results: {results_response.status_code}")
        print(results_response.text)
else:
    print(f"Login failed: {login_response.status_code}")
