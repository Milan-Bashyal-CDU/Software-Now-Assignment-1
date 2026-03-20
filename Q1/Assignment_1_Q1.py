# Assignment 1
# Question 1

# This function takes the user input and checks whether the password is strong, medium, or weak based on its length and the presence of digits and uppercase letters.  
def check_password_strength(password):
    length = len(password) # Calculate the length of the password
    has_digit = False
    has_upper = False
    for char in password: # Check if the password contains at least one digit
        if char.isdigit():
            has_digit = True
            break
            
    for char in password: # Check if the password contains at least one uppercase letter
        if char.isupper():
            has_upper = True
            break

    if length < 6: # If the password is less than 6 characters long, it is considered weak
        return "Weak"
    elif 6 <= length <= 10: # If the password is between 6 and 10 characters long, it is considered medium if it contains a digit, otherwise it is weak
        if has_digit:
            return "Medium"
        else:
            return "Weak"
    else: # If the password is more than 10 characters long, it is considered strong if it contains both a digit and an uppercase letter, otherwise it is medium

        if has_digit and has_upper:
            return "Strong"
        elif has_digit:
            return "Medium"
        else:
            return "Weak"


password = input("Enter your password: ") # Get the password input from the user

strength = check_password_strength(password) # Check the strength of the password using the function defined above. Pass the user input as an argument to the function and store the result in the variable 'strength'.

print("Password strength:", strength) # Print the strength of the password to the user.