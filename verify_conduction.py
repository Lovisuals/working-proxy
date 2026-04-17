import asyncio
import requests
import os
import sys
import socket

TUNNEL_URL = "http://localhost:8081"
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8582983053:AAGVZQbp4xdpIdY2lr2yqwNky7kopzfxijc")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "1626925451")

def check_tunnel():
    print(f"[*] Checking Tunnel at {TUNNEL_URL}...")
    try:
        resp = requests.get(TUNNEL_URL, timeout=5)
        print(f"[+] Tunnel Reachable. Status: {resp.status_code}")
        return True
    except Exception as e:
        print(f"[-] Tunnel Unreachable: {e}")
        return False

def check_telegram():
    print(f"[*] Verifying Telegram C2 connectivity...")
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
    try:
        resp = requests.get(url, timeout=10)
        if resp.json().get("ok"):
            print(f"[+] Telegram C2 Verified. Bot: @{resp.json()['result']['username']}")
            return True
        else:
            print(f"[-] Telegram C2 Auth Failed: {resp.text}")
    except Exception as e:
        print(f"[-] Telegram C2 Connectivity Error: {e}")
    return False

def check_files():
    required = ["tunnel.py", "conductor.py", "engine.py", "utils.py"]
    print(f"[*] Verifying core files...")
    all_found = True
    for f in required:
        if os.path.exists(f):
            print(f"[+] Found: {f}")
        else:
            print(f"[-] MISSING: {f}")
            all_found = False
    return all_found

def main():
    print("=== CORE CONDUCTION VERIFICATION ===")
    f = check_files()
    t = check_telegram()
    p = check_tunnel()
    
    if f and t:
        print("\n[SUCCESS] Baseline Conduction Suite Verified.")
        if not p:
            print("[NOTE] Tunnel is not running. Launch 'python tunnel.py' before starting campaign.")
    else:
        print("\n[FAILURE] Verification failed. Check requirements and file paths.")

if __name__ == "__main__":
    main()
