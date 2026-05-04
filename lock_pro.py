import os
import time

# Rangon ke codes
G = "\033[1;32m" # Green
R = "\033[1;31m" # Red
Y = "\033[1;33m" # Yellow
W = "\033[0m"    # Normal White

os.system('clear')
sahi_pin = "1234"
bar = 0

print(Y + "--- M.NAUMAN HACKER SHIELD ---" + W)

while True:
    pin = input(Y + "\nEnter PIN: " + W)
    bar = bar + 1
    
    print("Scanning...")
    time.sleep(1) # 1 second ka wait
    
    if pin == sahi_pin:
        print(G + "[+] ACCESS GRANTED! Welcome Boss." + W)
        break
    else:
        print(R + "[!] WRONG PIN! Koshish No: " + str(bar) + W)
        
        if bar >= 3:
            print(R + "\n[!!!] SECURITY BREACH! System Locking..." + W)
            time.sleep(2)
            os.system('clear')
            break

