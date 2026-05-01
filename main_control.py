import os
import subprocess

def run_menu():
    print("================================")
    print("   SECTOR 7: DEFENSE AI SYSTEM  ")
    print("================================")
    print("1. Train New Brain (defense_ai.py)")
    print("2. Run Field Simulation (deploy_defense.py)")
    print("3. Start Live Mic Defense (sector7_live.py)")
    print("4. Exit")
    print("================================")
    
    choice = input("Select Operation Mode: ")

    if choice == '1':
        print("\nStarting Training Mode...")
        subprocess.run(["python", "defense_ai.py"])
    elif choice == '2':
        if os.path.exists('sector7_signal_recovery.h5'):
            subprocess.run(["python", "deploy_defense.py"])
        else:
            print("Error: No trained brain found. Run Option 1 first!")
    elif choice == '3':
        if os.path.exists('sector7_signal_recovery.h5'):
            subprocess.run(["python", "sector7_live.py"])
        else:
            print("Error: No trained brain found. Run Option 1 first!")
    elif choice == '4':
        exit()
    else:
        print("Invalid Choice.")

if __name__ == "__main__":
    while True:
        run_menu()