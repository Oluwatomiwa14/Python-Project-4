attempts = 3
correct_password = "password123"
for _ in range(3):
    password_input = input("Enter your password: ")
    if password_input == correct_password:
        print("You have successfully logged on.")
        break
    else:
        attempts -= 1
        if attempts == 0:
            print("You are locked out of the system and should contact the administrator for more information.")
        else:
            print(f"Incorrect password. You have {attempts} attempts left.")
else:
    if attempts > 0:
        print("Welcome!")
    else:
        print("Access denied.")

