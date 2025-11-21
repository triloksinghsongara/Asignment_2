
student={}
logged=False
logged_user=" "
def register():
    name=input("enter your name")
    username=input("enter user name")
    email=input("enter your email")
    password=input("enter password")
    while(True):
        repassword=input("enter re password")
        if(password==repassword):
            break
        else:
            print("plese enter same password")
    
    student[username]={
        "name":name,
        "email":email,
        "password":password
    }
    print("ragistration succesfull")
    main()

def login():
    global logged,logged_user
    username=input("enter username")
    upassword=input("enter password")
    if username in student:
        if(student[username]["password"]==upassword):
            print(f'''
            login succesfull
''')
            logged_user=username
            logged=True
            main()
        else:
            print("wrong password")
    else:
        print("username not exist")
        return main()


    
def show_profile():
    global logged,logged_user
    if(not logged):
        print("plese login first")
        main()
    else:
        user=student[logged_user]
        print(f'''
username: {logged_user}
name:  {user["name"]}
email: {user["email"]}

''')
    
def update_profile():
    global logged,logged_user
    if(not logged):
        print("login first")
        return main()
    else:
        print("update dahsboard")
        user=student[logged_user]
        username=input("enter new user name")
        name=input("enter new name")
        user["name"]=name
        user["username"]=username
        print("updated succesfully")
        return main()


def logout():
    global logged
    if(not logged):
        print("you are already logged out")
        main()
    else:
        logged=False
        main()
def terminate():
    exit()

def main():
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()
main()