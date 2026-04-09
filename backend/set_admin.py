"""
One-time setup script:
1. Sets Firebase custom claim {role: 'admin'} on the admin email
2. Resets all Turso tables (clean slate)

Run once: python backend/set_admin.py
Requires: FIREBASE_CREDENTIALS_JSON env var set locally
"""
import os
import json
import sys

ADMIN_EMAIL = "killampudidevivaraprasad@gmail.com"

# ── Step 1: Set Firebase admin claim ─────────────────────────────────────────
def set_admin_claim():
    try:
        import firebase_admin
        from firebase_admin import credentials, auth

        cred_json = os.environ.get("FIREBASE_CREDENTIALS_JSON")
        if not cred_json:
            # Try reading from the downloaded JSON file path
            json_path = os.path.join(os.path.dirname(__file__), "..", "freelearn-lms-firebase-adminsdk-fbsvc-a25ab247c7.json")
            if os.path.exists(json_path):
                with open(json_path) as f:
                    cred_json = f.read()
            else:
                print("ERROR: Set FIREBASE_CREDENTIALS_JSON env var or place service account JSON in project root")
                sys.exit(1)

        cred = credentials.Certificate(json.loads(cred_json))
        try:
            app = firebase_admin.get_app()
        except ValueError:
            app = firebase_admin.initialize_app(cred)

        # Get user by email
        user = auth.get_user_by_email(ADMIN_EMAIL)
        print(f"Found user: {user.uid} ({user.email})")

        # Set custom claim
        auth.set_custom_user_claims(user.uid, {"role": "admin"})
        print(f"✅ Admin claim set for {ADMIN_EMAIL}")
        print(f"   UID: {user.uid}")
        print("   The user must sign out and sign back in for the claim to take effect.")

    except Exception as e:
        print(f"❌ Firebase error: {e}")
        sys.exit(1)


# ── Step 2: Reset Turso tables ────────────────────────────────────────────────
def reset_turso():
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from turso_models import reset_tables
        reset_tables()
        print("✅ Turso tables reset successfully")
    except Exception as e:
        print(f"❌ Turso error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    print("=== FreeLearn LMS Setup ===\n")
    print("Step 1: Setting Firebase admin claim...")
    set_admin_claim()
    print("\nStep 2: Resetting Turso database...")
    reset_turso()
    print("\n✅ Setup complete! You can now deploy.")
