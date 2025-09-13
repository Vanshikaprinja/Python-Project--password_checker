import re

def check_password_strength(password):
    if len(password) < 8:
        return "weak password - Enter atleast 8 characters"
    if not any(char.isdigit() for char in password):
        return "weak password -  password must contain a digit"
    if not any(char.isupper() for char in password):
        return "weak password - password must contain an upper character"
    if not any(char.islower() for char in password):
        return "weak password - password must contain an lower character"
    if not re.search(r'[!@#$%^&*()<>.?]', password):
        return "Medium password - password must contain a special char"
    
    return "Strong : Your password is secure"

def password_checker():
    print("Welcome to the password strength checker")

    while True:
        password = input("Enter your password (Or type 'exit' to quit): ")

        if password.lower() == 'exit' :
            print("Thank you for using this tool")
            break

        result = check_password_strength (password)
        print(result)

#Running program

if __name__ == "__main__" :
    password_checker()