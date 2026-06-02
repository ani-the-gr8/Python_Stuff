db_username = "habibi"
db_pass = "habibi69"

username = input("Enter your username: ")
password = input("Enter your password: ")

if db_username == username and db_pass == password:
    print("Access Granted")
if db_username != username or db_pass != password:
    print("Access Denied")

    