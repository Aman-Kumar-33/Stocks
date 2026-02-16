# # # angel_macd_bot/smart_auth.py

# # import pyotp
# # from SmartApi import SmartConnect
# # import config

# # def get_session():
# #     """Logs into Angel One and returns the session object."""
# #     try:
# #         # 1. Initialize SmartConnect
# #         smart_api = SmartConnect(api_key=config.API_KEY)
        
# #         # 2. Generate TOTP
# #         totp = pyotp.TOTP(config.TOTP_SECRET).now()
        
# #         # 3. Generate Session
# #         data = smart_api.generateSession(config.CLIENT_ID, config.PASSWORD, totp)
        
# #         if data['status']:
# #             print("Successfully connected to Angel One.")
# #             return smart_api
# #         else:
# #             print(f"Login Failed: {data.get('message')}")
# #             return None
            
# #     except Exception as e:
# #         print(f"Connection Error: {e}")
# #         return None


# # angel_macd_bot/smart_auth.py

# import pyotp
# from SmartApi import SmartConnect
# import config

# def get_session():
#     """Logs into Angel One and returns the session object."""
#     try:
#         # 1. Initialize SmartConnect
#         smart_api = SmartConnect(api_key=config.API_KEY)
        
#         # --- === FIX: AUTO-PADDING FOR TOTP SECRET === ---
#         secret = config.TOTP_SECRET.replace(" ", "") # Remove any accidental spaces
#         # Base32 secrets must have a length divisible by 8. We add '=' to fix this.
#         missing_padding = len(secret) % 8
#         if missing_padding != 0:
#             secret += '=' * (8 - missing_padding)
        
#         # 2. Generate TOTP using the padded secret
#         totp = pyotp.TOTP(secret).now()
        
#         # 3. Generate Session
#         data = smart_api.generateSession(config.CLIENT_ID, config.PASSWORD, totp)
        
#         if data['status']:
#             print("Successfully connected to Angel One.")
#             return smart_api
#         else:
#             print(f"Login Failed: {data.get('message')}")
#             return None
            
#     except Exception as e:
#         # This is where your "Incorrect padding" error was being caught
#         print(f"Connection Error: {e}")
#         return None



# angel_macd_bot/smart_auth.py

import pyotp
import base64
from SmartApi import SmartConnect
import config

def get_session():
    """Logs into Angel One and returns the session object."""
    try:
        # 1. Initialize SmartConnect
        smart_api = SmartConnect(api_key=config.API_KEY)
        
        # --- === ROBUST PADDING FIX === ---
        # 1. Clean the secret: remove spaces and newlines
        raw_secret = config.TOTP_SECRET.strip().replace(" ", "")
        
        # 2. Force valid Base32 padding
        # Base32 strings must be multiples of 8. This math adds 0-7 '=' signs.
        padded_secret = raw_secret + '=' * ((8 - len(raw_secret) % 8) % 8)
        
        # 3. Generate TOTP
        try:
            totp = pyotp.TOTP(padded_secret).now()
        except Exception as padding_err:
            print(f"DEBUG: Secret length is {len(raw_secret)}. Secret starts with: {raw_secret[:4]}")
            raise Exception(f"TOTP Generation Failed: {padding_err}")
        
        # 4. Generate Session
        data = smart_api.generateSession(config.CLIENT_ID, config.PASSWORD, totp)
        
        if data['status']:
            print("Successfully connected to Angel One.")
            return smart_api
        else:
            print(f"Login Failed: {data.get('message')}")
            return None
            
    except Exception as e:
        print(f"Connection Error: {e}")
        return None