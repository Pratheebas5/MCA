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
    response = requests.get("http://localhost:8000/api/users/me/comments", headers=headers)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nTotal comments: {data.get('total', 0)}")
        print(f"Items in response: {len(data.get('items', []))}")
        
        if data.get('items'):
            print("\nFirst 3 comments:")
            for i, comment in enumerate(data['items'][:3], 1):
                print(f"\n{i}. {comment.get('comment_text', 'N/A')[:80]}...")
                print(f"   Nature: {comment.get('nature', 'N/A')}")
                print(f"   Created: {comment.get('created_at', 'N/A')}")
else:
    print(f"Login failed: {login_response.status_code}")
