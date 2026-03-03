"""
Test Firebase API Key Restrictions
This script helps verify that your Firebase API key restrictions are working correctly
"""
import subprocess
import time
import webbrowser
import sys
import os

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_step(number, text):
    """Print a formatted step"""
    print(f"\n📋 Step {number}: {text}")
    print("-" * 60)

def check_backend_running():
    """Check if backend server is running"""
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 5000))
    sock.close()
    return result == 0

def check_frontend_running(port):
    """Check if frontend server is running on specified port"""
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', port))
    sock.close()
    return result == 0

def main():
    print_header("🧪 Firebase API Key Restriction Test")
    
    print("\nThis script will help you test if your Firebase restrictions are working.")
    print("We'll test two scenarios:")
    print("  1. ✅ Access from localhost:8000 (should work)")
    print("  2. ❌ Access from localhost:9000 (should fail)")
    
    # Check if backend is running
    print_step(1, "Checking Backend Server")
    if check_backend_running():
        print("✅ Backend server is running on port 5000")
    else:
        print("⚠️  Backend server is NOT running on port 5000")
        print("\nPlease start the backend server:")
        print("  cd backend")
        print("  python app.py")
        response = input("\nPress Enter after starting backend, or 'q' to quit: ")
        if response.lower() == 'q':
            return
    
    # Test 1: Port 8000 (should work)
    print_step(2, "Test 1 - Allowed Port (8000)")
    print("Testing access from http://localhost:8000 (should work)")
    
    if not check_frontend_running(8000):
        print("\n⚠️  Frontend server is NOT running on port 8000")
        print("\nStarting frontend server on port 8000...")
        print("Command: python -m http.server 8000")
        
        # Start server in background
        try:
            if sys.platform == 'win32':
                subprocess.Popen(
                    ['python', '-m', 'http.server', '8000'],
                    cwd='frontend',
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            else:
                subprocess.Popen(
                    ['python', '-m', 'http.server', '8000'],
                    cwd='frontend'
                )
            print("✅ Frontend server started on port 8000")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Failed to start server: {e}")
            print("\nPlease start it manually:")
            print("  cd frontend")
            print("  python -m http.server 8000")
            input("\nPress Enter after starting...")
    else:
        print("✅ Frontend server is already running on port 8000")
    
    print("\n📝 Manual Test Instructions:")
    print("1. Open browser: http://localhost:8000/signup.html")
    print("2. Click 'Continue with Google' button")
    print("3. Try to sign in with Google")
    print("\n✅ Expected Result: Google Sign-in should work normally")
    
    response = input("\nOpen browser now? (y/n): ")
    if response.lower() == 'y':
        webbrowser.open('http://localhost:8000/signup.html')
        print("✅ Browser opened")
    
    input("\n⏸️  Test the Google Sign-in, then press Enter to continue...")
    
    result1 = input("\n❓ Did Google Sign-in work on port 8000? (y/n): ")
    
    # Test 2: Port 9000 (should fail)
    print_step(3, "Test 2 - Restricted Port (9000)")
    print("Testing access from http://localhost:9000 (should fail)")
    
    if not check_frontend_running(9000):
        print("\n⚠️  Frontend server is NOT running on port 9000")
        print("\nStarting frontend server on port 9000...")
        print("Command: python -m http.server 9000")
        
        # Start server in background
        try:
            if sys.platform == 'win32':
                subprocess.Popen(
                    ['python', '-m', 'http.server', '9000'],
                    cwd='frontend',
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            else:
                subprocess.Popen(
                    ['python', '-m', 'http.server', '9000'],
                    cwd='frontend'
                )
            print("✅ Frontend server started on port 9000")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Failed to start server: {e}")
            print("\nPlease start it manually in a NEW terminal:")
            print("  cd frontend")
            print("  python -m http.server 9000")
            input("\nPress Enter after starting...")
    else:
        print("✅ Frontend server is already running on port 9000")
    
    print("\n📝 Manual Test Instructions:")
    print("1. Open browser: http://localhost:9000/signup.html")
    print("2. Click 'Continue with Google' button")
    print("3. Try to sign in with Google")
    print("\n❌ Expected Result: Should show error like:")
    print("   'This API key is not authorized to use this service or API'")
    print("   or 'API key not valid. Please pass a valid API key.'")
    
    response = input("\nOpen browser now? (y/n): ")
    if response.lower() == 'y':
        webbrowser.open('http://localhost:9000/signup.html')
        print("✅ Browser opened")
    
    input("\n⏸️  Test the Google Sign-in, then press Enter to continue...")
    
    result2 = input("\n❓ Did Google Sign-in FAIL on port 9000 with an error? (y/n): ")
    
    # Results
    print_header("📊 Test Results")
    
    print("\nTest 1 - Port 8000 (Allowed):")
    if result1.lower() == 'y':
        print("  ✅ PASS - Google Sign-in worked as expected")
    else:
        print("  ❌ FAIL - Google Sign-in should have worked")
        print("  💡 Tip: Make sure you added http://localhost:8000/* to restrictions")
    
    print("\nTest 2 - Port 9000 (Restricted):")
    if result2.lower() == 'y':
        print("  ✅ PASS - Google Sign-in failed as expected")
    else:
        print("  ❌ FAIL - Google Sign-in should have failed")
        print("  💡 Tip: Restrictions may not be active yet (wait 5-10 minutes)")
    
    # Overall result
    print("\n" + "="*60)
    if result1.lower() == 'y' and result2.lower() == 'y':
        print("🎉 SUCCESS! Your Firebase API key restrictions are working!")
        print("\nWhat this means:")
        print("  ✅ Your API key only works from localhost:8000")
        print("  ✅ Unauthorized domains cannot use your Firebase")
        print("  ✅ Your application is more secure")
    elif result1.lower() == 'y' and result2.lower() != 'y':
        print("⚠️  PARTIAL SUCCESS")
        print("\nPort 8000 works, but port 9000 also works.")
        print("This means restrictions are not active yet.")
        print("\n💡 Possible reasons:")
        print("  1. Restrictions take 5-10 minutes to propagate")
        print("  2. You didn't save the restrictions in Google Cloud Console")
        print("  3. You added port 9000 to the allowed list")
        print("\n🔧 What to do:")
        print("  1. Wait 10 minutes and test again")
        print("  2. Verify restrictions in Google Cloud Console")
        print("  3. Make sure you clicked 'Save'")
    else:
        print("❌ TESTS FAILED")
        print("\nNeither port is working correctly.")
        print("\n💡 Possible reasons:")
        print("  1. Firebase configuration is incorrect")
        print("  2. Restrictions are too strict")
        print("  3. Backend server is not running")
        print("\n🔧 What to do:")
        print("  1. Check browser console (F12) for errors")
        print("  2. Verify Firebase config in frontend/js/firebase-config.js")
        print("  3. Check that backend server is running")
        print("  4. Try removing restrictions temporarily to test")
    
    print("="*60)
    
    print("\n📝 Next Steps:")
    print("1. If tests passed: You're done! ✅")
    print("2. If tests failed: Check the tips above")
    print("3. Read FIREBASE_API_KEY_RESTRICTION_GUIDE.md for troubleshooting")
    
    print("\n🧹 Cleanup:")
    print("You can stop the server on port 9000 (it's not needed)")
    print("Keep the server on port 8000 running for development")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
