import time
import sys
import os
import random
import winsound  
from datetime import datetime

# ANSI Color Codes
GREEN = '\033[92m'
RED = '\033[91m'
BRIGHT = '\033[1m'
RESET = '\033[0m'

# Keeping a standard width for headers
SCREEN_WIDTH = 100

def play_note(freq, duration):
    """Plays a specific frequency for a set duration."""
    winsound.Beep(freq, duration)

def typewriter(text, speed=0.03, sound=False):
    """Prints text character by character with mechanical sounds."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        if sound and char != " ":
            winsound.Beep(600, 10) 
        time.sleep(speed)
    print()

def run_loading():
    """Boot sequence reset to left-alignment."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(GREEN + BRIGHT)
    
    # Startup Melody (C Major Arpeggio)
    play_note(523, 100) # C5
    play_note(659, 100) # E5
    play_note(783, 100) # G5
    play_note(1046, 200) # C6

    print("""
    ██████╗  ██████╗  ██████╗ ███████╗██╗███╗   ██╗ ██████╗
    ██╔══██╗██╔═══██╗██╔═══██╗██╔════╝██║████╗  ██║██╔════╝
    ██║  ██║██║   ██║██║   ██║█████╗  ██║██╔██╗ ██║██║     
    ██║  ██║██║   ██║██║   ██║██╔══╝  ██║██║╚██╗██║██║     
    ██████╔╝╚██████╔╝╚██████╔╝██║     ██║██║ ╚████║╚██████╗
    ╚═════╝  ╚═════╝  ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═══╝ ╚═════╝""")
    
    print(f"\nNODE ID: {os.getpid()}-{random.randint(100,999)}")
    print(f"OS VER: 4.2.0-STABLE | {datetime.now().strftime('%Y-%m-%d')}")
    print("-" * 65)

    boot_tasks = [
        "ENCRYPTING RSA KEYS", "BUFFERING VAULT DATA", 
        "SYNCING LEDGERS", "CHECKING HNI RECORDS",
        "ESTABLISHING VPN TUNNEL", "VERIFYING BLOCKCHAIN HASH"
    ]
    
    for task in random.sample(boot_tasks, 4):
        sys.stdout.write(f">>> {task}...")
        sys.stdout.flush()
        play_note(400, 50) 
        time.sleep(random.uniform(0.3, 0.7))
        print(" [ OK ]")

    width = 40
    print(f"\n[ REMOTE SERVER SYNCHRONIZATION ]")
    for i in range(width + 1):
        percent = int((i / width) * 100)
        bar = "█" * i + "░" * (width - i)
        live_clock = datetime.now().strftime("%H:%M:%S.%f")[:-4]
        sys.stdout.write(f"\r    [{bar}] {percent}% | SYNC_TIME: {live_clock}")
        sys.stdout.flush()
        if i % 10 == 0: play_note(1200, 30)
        if i in [width//4, width//2, width-3]: 
            play_note(800, 200)
            time.sleep(random.uniform(0.4, 0.8))
        else:
            time.sleep(0.04)

    print(f"\n\n{'=' * 65}")
    print(f"SECURE UPLINK ESTABLISHED - WELCOME TO DOOFINC")
    print(f"{'=' * 65}")
    play_note(1046, 100)
    play_note(1318, 100)
    print(RESET)
    time.sleep(1.2)

def run_shutdown():
    """Termination sequence reset to left-alignment."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(RED + BRIGHT)
    play_note(300, 400)
    typewriter(">>> INITIATING TERMINATION SEQUENCE...", speed=0.05)
    for _ in range(5):
        print(f"DE-INDEXING NODE: {random.randint(100000, 999999)}... [DISCONNECTED]")
        play_note(200, 50)
        time.sleep(0.08)

    width = 30
    print("\n")
    for i in range(width, -1, -1):
        bar = "█" * i + " " * (width - i)
        sys.stdout.write(f"\r    POWERING DOWN: [{bar}] {int((i/width)*100)}%")
        sys.stdout.flush()
        if i % 5 == 0: play_note(100 + (i * 10), 50)
        time.sleep(0.04)
        
    print("\n\n>>> [OFFLINE] CONNECTION SEVERED.")
    typewriter(">>> MEMORY PURGED. SESSION ENDED.", speed=0.05)
    play_note(400, 150)
    play_note(300, 150)
    play_note(200, 300)
    print(RESET)
    time.sleep(1)
    sys.exit()

def display_header(user_name="GUEST", role="guest"):
    """Refreshes screen and displays a standard left-aligned header."""
    os.system('cls' if os.name == 'nt' else 'clear')
    COLORS = {
        "guest": '\033[97m', "customer": '\033[92m', 
        "emp": '\033[94m', "admin": '\033[91m'
    }
    theme = COLORS.get(role.lower(), COLORS["guest"])
    
    now = datetime.now()
    date_str = now.strftime("%d-%m-%Y")
    time_str = now.strftime("%H:%M:%S")

    print(theme + BRIGHT + "═" * SCREEN_WIDTH)
    print(f" SABBYDOOF CENTRAL BANK | DATE: {date_str} | TIME: {time_str}")
    print(f" LOGGED IN AS: {user_name.upper()} | ACCESS: {role.upper()}")
    print("═" * SCREEN_WIDTH)

def sync_animation(role="guest"):
    """Plays left-aligned role-colored sync animation."""
    COLORS = {
        "guest": '\033[97m', "customer": '\033[92m', 
        "emp": '\033[94m', "admin": '\033[91m'
    }
    color = COLORS.get(role.lower(), COLORS["guest"])
    sys.stdout.write(color + "\n    SYNCING SECURE SESSION")
    for _ in range(3):
        time.sleep(0.3)
        sys.stdout.write(".")
        sys.stdout.flush()
    print('\033[0m')

def logout_animation(person, role="guest"):
    """Plays left-aligned role-colored sync animation."""
    COLORS = {
        "guest": '\033[97m', "customer": '\033[92m', 
        "emp": '\033[94m', "admin": '\033[91m'
    }
    color = COLORS.get(role.lower(), COLORS["guest"])
    sys.stdout.write(color + f"\n    ENDING {person} SESSION")
    for _ in range(3):
        time.sleep(0.3)
        sys.stdout.write(".")
        sys.stdout.flush()
    print('\033[0m')