
import openpyxl

# Open the Excel file
workbook = openpyxl.load_workbook("users.xlsx")

# Select the active sheet
sheet = workbook.active

# Keep asking for login until the user enters correct details
while True:

    # Get login details from the terminal
    entered_username = input("Enter username: ")
    entered_password = input("Enter password: ")

    # Initially, login is not successful
    login_success = False

    # Read each user from the Excel sheet
    for row in sheet.iter_rows(min_row=2, values_only=True):

        username = row[0]
        password = row[1]
        name = row[2]
        role = row[3]

        # Compare username and password
        if entered_username == username and entered_password == str(password):

            print("\nLogin Successful!")
            print("Welcome", name)
            print("Role:", role)

            login_success = True
            break

    # If login is successful, stop asking
    if login_success:
        break

    # If login fails, ask the user to try again
    print("\nInvalid username or password.")
    print("Please try again.\n")
