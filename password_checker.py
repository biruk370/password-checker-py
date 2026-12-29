import math
password=input("please Enter the password: ")
has_upper=False
has_lower=False
has_digit=False
has_symbol=False
score=0
pool=0
try:
   with open("common_passwords.txt","r") as f:
       common_passwords = {line.strip().lower() for line in f if line.strip()}
except FileNotFoundError:
    print("Warning: common_passwords.txt file not found. Skipping common password check.")
    common_passwords = set()
if password.lower() in common_passwords:
    print("Very Weak - Common password!")
else:
    for ch in password:
        if ch.isupper():
            has_upper=True
        elif ch.islower():
            has_lower=True
        elif ch.isdigit():
            has_digit=True
        elif not ch.isalnum() and not ch.isspace():
            has_symbol=True
    if len(password)>=8:
        score+=1
    else:
        print("-password must have at least 8 characters")
    if has_upper:
       score+=1
       pool+=26
    else:
        print("-password must have at least one upper case letter")
    if has_lower:
       score+=1
       pool+=26
    else:
        print("-password must have at least one lower case letter")
    if has_digit:
       score+=1
       pool+=10
    else:
        print("-password must have at least one digit")
    if has_symbol:
       score+=1
       pool+=32
    else:
        print("-password must have at least one symbol")
    entropy=len(password)*math.log2(pool) if pool>0 else 0

    if entropy < 28:
        strength = "Very Weak"
    elif entropy < 36:
        strength = "Weak"
    elif entropy < 60:
        strength = "Medium"
    elif entropy < 128:
        strength = "Strong"
    else:
        strength = "Very Strong"
    print(f"Password strength: {strength}")
    print(f"Score:{score}/5") 
    print(f"Entropy:{entropy:.2f} bits")