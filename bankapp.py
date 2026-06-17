import loadingscreen
import BankClass
import os
import sys

def start_application():
    try:
        # 1. Run the boot animation
        loadingscreen.run_loading()
        
        # 2. Clear the screen for a clean start of the bank menu
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 3. Transfer control to your main BankClass logic
        BankClass.main()
        
    except KeyboardInterrupt:
        # Handles Ctrl+C gracefully
        print("\n\n" + loadingscreen.RED + "[!] EMERGENCY OVERRIDE DETECTED.")
        print("[!] TERMINATING ALL SESSIONS..." + loadingscreen.RESET)
        sys.exit()
    except Exception as e:
        print(f"CRITICAL SYSTEM ERROR: {e}")
        input("Press Enter to close...")

if __name__ == "__main__":
    start_application()