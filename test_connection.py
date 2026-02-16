# angel_macd_bot/test_connection.py

from smart_auth import get_session

print("Testing Angel One Connection...")
session = get_session()

if session:
    print("--- CONNECTION TEST PASSED ---")
    # Fetch profile to verify
    profile = session.getProfile(session.getfeedToken())
    print(f"Welcome, {profile['data']['name']}")
else:
    print("--- CONNECTION TEST FAILED ---")