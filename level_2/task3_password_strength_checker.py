password=input("enter a password :")
if len(password ) < 8 :
    print("weak password")
elif password.isalpha():
    print("medium password")
elif password.isdigit():
    print("medium password")
elif password.isalnum():
    print("strong password")
else:
    print("very strong password ")
