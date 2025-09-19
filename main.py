user_name=input("Enter the user name to store in the file:")
if user_name:
    with open('user_info.txt','a') as file:
        file.write(user_name +"\n")
show_info=(input("Do you want to see all user name :Y/N:"))
if show_info=='Y' :
    try:
        with open('user_info.txt','r') as file:
            content = file.readlines()
    except Exception as e:
        print(e, type(e))
        
    else:
        for line in content:
            print(f'{line.rsplit()}')                 
           