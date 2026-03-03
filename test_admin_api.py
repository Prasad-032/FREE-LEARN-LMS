"""
Test script for Admin API endpoints
Run this to verify the admin APIs are working
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"
ADMIN_ID = "super_admin"

def test_admin_stats():
    """Test the admin stats endpoint"""
    print("\n" + "="*50)
    print("Testing Admin Stats API")
    print("="*50)
    
    try:
        url = f"{BASE_URL}/admin/stats?admin_id={ADMIN_ID}"
        headers = {"X-User-ID": ADMIN_ID}
        
        print(f"URL: {url}")
        print(f"Headers: {headers}")
        
        response = requests.get(url, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Stats API working!")
            return True
        else:
            print("❌ Stats API failed!")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_admin_users():
    """Test the admin users endpoint"""
    print("\n" + "="*50)
    print("Testing Admin Users API")
    print("="*50)
    
    try:
        url = f"{BASE_URL}/admin/users?admin_id={ADMIN_ID}"
        headers = {"X-User-ID": ADMIN_ID}
        
        print(f"URL: {url}")
        print(f"Headers: {headers}")
        
        response = requests.get(url, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Users API working!")
            return True
        else:
            print("❌ Users API failed!")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_backend_running():
    """Test if backend is running"""
    print("\n" + "="*50)
    print("Testing Backend Server")
    print("="*50)
    
    try:
        response = requests.get(BASE_URL)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Backend server is running!")
            return True
        else:
            print("❌ Backend server returned error!")
            return False
            
    except Exception as e:
        print(f"❌ Backend server is NOT running!")
        print(f"Error: {e}")
        print("\nPlease start the backend server:")
        print("  cd backend")
        print("  python app.py")
        return False

if __name__ == "__main__":
    print("\n🧪 Admin API Test Suite")
    print("="*50)
    
    # Test 1: Backend running
    if not test_backend_running():
        print("\n❌ Backend server is not running. Please start it first.")
        exit(1)
    
    # Test 2: Stats API
    stats_ok = test_admin_stats()
    
    # Test 3: Users API
    users_ok = test_admin_users()
    
    # Summary
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    print(f"Backend Running: ✅")
    print(f"Stats API: {'✅' if stats_ok else '❌'}")
    print(f"Users API: {'✅' if users_ok else '❌'}")
    
    if stats_ok and users_ok:
        print("\n🎉 All tests passed! Admin dashboard should work.")
    else:
        print("\n❌ Some tests failed. Check the errors above.")
