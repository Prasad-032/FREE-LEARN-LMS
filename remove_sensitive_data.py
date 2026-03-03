"""
Script to remove Firebase credentials from HTML files
and replace with external config import
"""
import re
import os

def remove_firebase_config_from_file(filepath):
    """Remove hardcoded Firebase config and replace with import"""
    
    print(f"\n📝 Processing: {filepath}")
    
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern to match Firebase config object
    firebase_config_pattern = r'const firebaseConfig = \{[^}]+apiKey:[^}]+\};'
    
    # Check if Firebase config exists
    if not re.search(firebase_config_pattern, content, re.DOTALL):
        print(f"⚠️  No Firebase config found in {filepath}")
        return False
    
    # Replace with import statement
    replacement = '''// Import Firebase config from external file (not committed to Git)
        // Make sure to create frontend/js/firebase-config.js from firebase-config.example.js
        import { firebaseConfig } from './js/firebase-config.js';'''
    
    # Replace the config
    new_content = re.sub(firebase_config_pattern, replacement, content, flags=re.DOTALL)
    
    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ Removed Firebase config from {filepath}")
    return True

def update_admin_password_in_file(filepath, new_password="CHANGE_THIS_PASSWORD"):
    """Replace hardcoded admin password with placeholder"""
    
    print(f"\n📝 Processing: {filepath}")
    
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace Admin@123 with placeholder
    if 'Admin@123' in content:
        new_content = content.replace('Admin@123', new_password)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✅ Updated admin password in {filepath}")
        return True
    else:
        print(f"⚠️  No admin password found in {filepath}")
        return False

def main():
    print("="*60)
    print("🔒 Security Fix: Removing Sensitive Data")
    print("="*60)
    
    # Files with Firebase config
    firebase_files = [
        'frontend/index.html',
        'frontend/signup.html',
        'frontend/test-firebase.html'
    ]
    
    # Files with admin password
    password_files = [
        'frontend/index.html'
    ]
    
    print("\n📋 Step 1: Removing Firebase Credentials")
    print("-" * 60)
    
    firebase_updated = 0
    for filepath in firebase_files:
        if remove_firebase_config_from_file(filepath):
            firebase_updated += 1
    
    print("\n📋 Step 2: Updating Admin Password")
    print("-" * 60)
    print("⚠️  WARNING: You need to manually set a strong password!")
    print("⚠️  Current placeholder: CHANGE_THIS_PASSWORD")
    
    password_updated = 0
    for filepath in password_files:
        if update_admin_password_in_file(filepath):
            password_updated += 1
    
    print("\n" + "="*60)
    print("📊 Summary")
    print("="*60)
    print(f"✅ Firebase configs removed: {firebase_updated}/{len(firebase_files)}")
    print(f"✅ Admin passwords updated: {password_updated}/{len(password_files)}")
    
    print("\n" + "="*60)
    print("⚠️  IMPORTANT NEXT STEPS")
    print("="*60)
    print("1. Set a strong admin password in frontend/index.html")
    print("2. Create frontend/js/firebase-config.js from the example file")
    print("3. Go to Firebase Console and restrict your API key")
    print("4. Test that everything still works")
    print("5. Commit and push changes")
    print("6. Clean Git history (see SECURITY_FIX_URGENT.md)")
    
    print("\n✅ Script completed!")

if __name__ == "__main__":
    main()
