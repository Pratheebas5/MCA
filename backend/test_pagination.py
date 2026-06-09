import requests

# Login as Rajesh
login_response = requests.post("http://localhost:8000/api/auth/login", json={
    "email": "rajesh@caconsulting.in",
    "password": "User@123"
})

if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get my submissions with different page sizes
    print("Testing different page sizes:\n")
    
    for per_page in [20, 50, 100]:
        response = requests.get(
            f"http://localhost:8000/api/users/me/comments?per_page={per_page}",
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"per_page={per_page}:")
            print(f"  Total: {data.get('total', 0)}")
            print(f"  Items returned: {len(data.get('items', []))}")
            print(f"  Page: {data.get('page', 1)}")
            print()
else:
    print(f"Login failed: {login_response.status_code}")
