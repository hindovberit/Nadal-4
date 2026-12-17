# Kasutajanime ja parooli kontroll

username = input("Sisesta kasutajanimi:")
password = input("Sisesta parool:")

# OR
if username != "user" or password != "1234":
    print("Access denied!")
else:
    print("Welcome!")

# AND
# if username == "user" and password == "1234":
#     print("Welcome!")
# else:
#     print("Access denied!")
