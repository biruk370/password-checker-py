#Password Strength Checker

A Python CLI tool evaluate password strength by checking against a local common-password list and scoring character diversity and length.


##Features

-Checks input by reading file `common_passwords.txt` using case-insensetive `set` lookups for maching enterd password

-Evaluates length (8+ characters),uppercase,lowercase,digits,and symbols.

-Assign a score out of 5(`Weak`, `Medium`, `Strong`) or `Very Weak - Common password!`


##Project Structure

|-- password_checker.py

|-- common_passwords.txt

|-- README.md

How To Run
1.Clone Repository

  git clone [https://github.com/biruk370/Passwordchecker.git](https://github.com/biruk370/Passwordchecker.git)
   
   cd Passwordchecker
   
2.Make Sure common_passwords.txt is in the same directory.

3.Run the Script by using:
 python3 password_checker.py
 
4.Example Output

 Please enter the password: MyPass!23
 
Password is strong

Score: 5/5

Limitation & Future Improvements 

Detect common words embedded inside longer passwords (e.g., my_password_2026).

Handle leetspeak substitutions (e.g., @ for a, 0 for o).

Add automated tests and refactor checks into reusable functions.
