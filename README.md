# Password Strength Checker

A Python CLI tool evaluate password strength by checking against a local common-password list and scoring character diversity and length.


## Features

-Checks input by reading file `common_passwords.txt` using case-insensitive `set` lookups for maching enterd password

-Evaluates length (8+ characters),uppercase,lowercase,digits,and symbols.

-Assign a score out of 5(like 3/5)

-use Entropy to caliculate password sterength E = L * log2(N) and Assign password strength based on below table


entropy                       strength

< 28 bits                     Very Weak

28 - 35                       Weak

36 - 59                       Medium

60 - 127                      Strong

> = 128                       Very Strong


## Project Structure

|-- password_checker.py

|-- common_passwords.txt

|-- README.md

How To Run
1.Clone Repository

  ```git clone [https://github.com/biruk370/Passwordchecker.git](https://github.com/biruk370/Passwordchecker.git)```
   
   ```cd Passwordchecker```
   
2.Make Sure common_passwords.txt is in the same directory.

3.Run the Script by using:
 ```python3 password_checker.py```
 
4.Example Output

please Enter the password: Ab!

-password must have at least 8 characters

-password must have at least one digit

Password strength: Very Weak

Score:3/5

Entropy:19.18 bits

please Enter the password: Password1!

Very Weak - Common password!



Limitation & Future Improvements 

- Detect common words embedded inside longer passwords (e.g., my_password_2026).

- Handle leetspeak substitutions (e.g., @ for a, 0 for o).

- Add automated tests and refactor checks into reusable functions.

- Naive entropy estimation:** The entropy formula (`L × log2(R)`) assumes characters are chosen uniformly at random. It does not penalize predictable patterns such as repeated characters (e.g., `AAAAaaaa1111!!!!`), sequential characters (`123456`), or keyboard walks (`Qwerty!123`), so those passwords can receive an inflated bit score.

