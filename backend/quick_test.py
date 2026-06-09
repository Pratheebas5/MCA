import requests

# Login as Rajesh
login_response = requests.post("http://localhost:8000/api/auth/login", json={
    "email": "rajesh@caconsulting.in",
    "password": "User@123"
})

if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get my submissions
    response = requests.get(
        "http://localhost:8000/api/users/me/comments?per_page=100",
        headers=headers
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Total: {data.get('total', 0)}")
        print(f"Items returned: {len(data.get('items', []))}")
        print(f"Page: {data.get('page', 1)}")
        print(f"Per page: {data.get('per_page', 20)}")
        
        if data.get('items'):
            print(f"\nFirst 3 comments:")
            for i, comment in enumerate(data['items'][:3], 1):
                print(f"{i}. {comment.get('comment_text', 'N/A')[:60]}...")
    else:
        print(f"Error: {response.text}")
else:
    print(f"Login failed: {login_response.status_code}")
