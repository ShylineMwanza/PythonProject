User = {
    "name": "Shyline",
    "password": "MWANZASHYLINE"
}

username = str(input("enter you name: "))
password = str(input("Enter your password: "))

def login(username, password):
    if username == User["name"] and password == User["password"]:
        print(f"Succesful, {username}!")
    else:
        print("Invalid details")
login(username, password)