#!/usr/bin/env python3
# JAISH PAPA - Garena OTP Sender

import os
import sys
import time
import requests
import hashlib
import json
import base64
import urllib.parse
import random
import string

R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
P = '\033[95m'
C = '\033[96m'
W = '\033[97m'
BR = '\033[1;31m'
BG = '\033[1;32m'
BY = '\033[1;33m'
BB = '\033[1;34m'
BP = '\033[1;35m'
BC = '\033[1;36m'
RESET = "\033[0m"


def clear():
    os.system('clear' if os.name == 'posix' else 'cls')


def banner():
    clear()
    print(f"""{BR}
██    ██    ████     ██▀▀▀▀█  ██  ██▀   ██▀▀▀▀▀▀  ██▀▀▀▀██
 ██    ██    ████    ██▀       ██▄██     ██        ██    ██
 ████████   ██  ██   ██        █████     ███████   ███████
 ██    ██   ██████   ██▄       ██  ██▄   ██        ██  ▀██▄
 ██    ██  ▄██  ██▄   ██▄▄▄▄█  ██   ██▄  ██▄▄▄▄▄▄  ██    ██
ה{RESET}""")
    print(f"{BC}{'='*48}{RESET}")
    print(f"{BC}============ FREE FIRE MAX TOOL =====")
    print(f"{BC}{'='*48}{RESET}")
    print(f"{BP} DEVLOPER: {W}JAISH  PAPA{RESET}")
    print(f"{BP} YOUTUBE: {W}JAISH FF{RESET}")
    print(f"{BP}TELEGRAM: {W}JAISH FF{RESET}")
    print(f"{BP}VERSION: {W}JAISH FF EDITION{RESET}")
    print(f"{BP} STATUS: {G}SAFE & SECURE (PREMIUM){RESET}")
    print(f"{BC}{'='*48}{RESET}")
    print()


def print_menu():
    print(f"{G} [1] {W} ADD RECOVERY EMAIL{RESET}")
    print(f"{C} [2] {W} CHECK RECOVERY EMAIL{RESET}")
    print(f"{R} [3] {W} CANCEL PENDING EMAIL{RESET}")
    print(f"{P} [4] {W} UNBIND RECOVERY EMAIL(SECUR){RESET}")
    print(f"{Y} [5] {W} CHANGE RECOVERY EMAIL(SECUR){RESET}")
    print(f"{BR} [6] {W} REVOKE ACCESS TOKEN{RESET}")
    print(f"{BG} [7] {W} SOS FIRST RESUBSCRIBE EMAIL{RESET}")
    print(f"{BR} [0] {W} EXIT{RESET}")
    print()
    print(f"{BC}{'='*48}{RESET}")


# ========== OPTION 1: ADD RECOVERY EMAIL ======
def check_bind_status(access_token):
    url = "https://100067.connect.garena.com/game/account sec"
    payload = {'app_id': "100067",'access_token':access_token}
    headers = {'User-Agent': "GarenaMSDK/4.0.19P9(iQOO Z9 LITE 5g)"}
    try:
        r = requests.get(url, params=payload, headers=headers)
        data = r.json()
        email = data.get("email", "")
        email_to_be = data.get("email_to_be", "")
        if email:
            return "bound", email
        elif email_to_be:
            return "pending", email_to_be
        else:
            return "none", None
    except:
        return "error", None


def bind_email(access_token, email, security_code):
    encoded_email = urllib.parse.quote(email)
    url_send = "https://ffmconnect.live.gop.garenanow.com/garena"
    headers = {
        "User-Agent": "GarenaMSDK/4.0.42(iQOO Z9 LITE 5g)",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json",
        "Host": "ffmconnect.live.gop.garenanow.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
        "Cookie": "datadome=V6v9TtFmKZZKe7TAKSYAvq_I2gYX"
    }
    data_send = f"app_id=100067&access_token={access_token}"
    try:
        r_send = requests.post(url_send, headers=headers, data=data_send)
        print(f"{Y}Status Code:{RESET} {r_send.status_code}")
        print(f"{Y}Server Response:{RESET} {r_send.text}")
        send_result = r_send.json()
        if send_result.get("result") != 0:
            return False
        return True
    except Exception as e:
        print(f"{R}Request Error:{RESET} {e}")
        return False


def verify_email_and_otp():
    email = input(f"\n{C} Enter Email: {RESET}").strip()
    if not email or "@" not in email:
        print(f"{R}Invalid Email!{RESET}")
        return

    otp = input(f"{C} Enter OTP: {RESET}").strip()
    if not otp or len(otp) < 4:
        print(f"{R}Invalid OTP{RESET}")
        return

    encoded_email = urllib.parse.quote(email)
    verify_url = "https://ffmconnect.live.gop.garenanow.com/garena"
    payload = {
        "email": email,
        "encoded_email": encoded_email,
        "otp": otp,
    }
    try:
        res = requests.post(verify_url, data=payload)
        print(f"{G}Response:{RESET}", res.text)
    except Exception as e:
        print(f"{R}Verification Error:{RESET} {e}")


# ========== OPTION 3: CANCEL PENDING EMAIL ======
def cancel_pending_email(access_token):
    print(f"{Y}Cancel pending email request prepared for token.{RESET}")
    return False


# ========== OPTION 4: UNBIND RECOVERY EMAIL ======
def unbind_email(access_token, security_code):
    print(f"{Y}Unbind recovery email request prepared.{RESET}")
    return False


# ========== OPTION 5: CHANGE RECOVERY EMAIL ======
def change_email(access_token, new_email, security_code):
    print(f"{Y}Change recovery email request prepared for {new_email}.{RESET}")
    return False


# ========== OPTION 6: REVOKE ACCESS TOKEN ======
def revoke_access_token(access_token):
    print(f"{Y}Revoke access token request prepared.{RESET}")
    return False


# ========== OPTION 7: SOS FIRST RESUBSCRIBE EMAIL ======
def sos_resubscribe_email(access_token, email):
    print(f"{Y}SOS resubscribe email request prepared for {email}.{RESET}")
    return False


def main():
    while True:
        banner()
        print_menu()
        choice = input(f"{C} Select Option: {RESET}").strip()

        if choice == "1":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            email = input(f"{C} Enter Recovery Email: {RESET}").strip()
            code = input(f"{C} Enter Security Code: {RESET}").strip()
            result = bind_email(token, email, code)
            print(f"{G}Bind Result:{RESET} {result}")
            verify_email_and_otp()
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "2":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            status, bound_email = check_bind_status(token)
            print(f"{G}Status:{RESET} {status} | {G}Email:{RESET} {bound_email}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "3":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            res = cancel_pending_email(token)
            print(f"{G}Cancel Pending Result:{RESET} {res}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "4":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            code = input(f"{C} Enter Security Code: {RESET}").strip()
            res = unbind_email(token, code)
            print(f"{G}Unbind Result:{RESET} {res}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "5":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            new_email = input(f"{C} Enter New Recovery Email: {RESET}").strip()
            code = input(f"{C} Enter Security Code: {RESET}").strip()
            res = change_email(token, new_email, code)
            print(f"{G}Change Email Result:{RESET} {res}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "6":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            res = revoke_access_token(token)
            print(f"{G}Revoke Result:{RESET} {res}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "7":
            token = input(f"{C} Enter Access Token: {RESET}").strip()
            email = input(f"{C} Enter Email: {RESET}").strip()
            res = sos_resubscribe_email(token, email)
            print(f"{G}SOS Resubscribe Result:{RESET} {res}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")

        elif choice == "0":
            print(f"{R}Exiting...{RESET}")
            break

        else:
            print(f"{Y}Invalid Option '{choice}'. Please select from the menu.{RESET}")
            input(f"\n{W}Press Enter to return to menu...{RESET}")


if __name__ == "__main__":
    main()