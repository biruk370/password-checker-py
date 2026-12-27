password=input("please Enter the password: ")
has_upper=False
has_lower=False
has_digit=False
has_symbol=False
score=0
try:
   with open("common_passwords.txt","r") as f:
       common_passwords = {line.strip().lower() for line in f if line.strip()}
except FileNotFoundError:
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
    else:
        print("-password must have at least one upper case letter")
    if has_lower:
       score+=1
    else:
        print("-password must have at least one lower case letter")
    if has_digit:
       score+=1
    else:
        print("-password must have at least one digit")
    if has_symbol:
       score+=1
    else:
        print("-password must have at least one symbol")
    if score==5:
        print("password is strong")
    elif score==4 or score==3:
        print("password is medium")
    elif score<=2:   
        print("password is weak")
    print(f"Score:{score}/5") 