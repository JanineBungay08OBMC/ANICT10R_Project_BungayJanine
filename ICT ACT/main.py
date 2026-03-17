registration = input("Are you done with the registration?")
if registration == "Yes" :

    clearance = input ("Do you have a clearance from the clinic?")
    if clearance == "Yes" : 
        grade = int(input("What is your Grade Level"))

        if grade == 7 :
            section = input("What is your section?")
            if section == "Emerald" :
                print("Welcome to Green Hornets")
            elif section == "Ruby":
                print("Welcome to Green Hornets")

        elif grade == 8:
            section = input("What is your section?")
            if section == "Emerald" :
                print("Welcome to Red Bulldogs")
            elif section == "Ruby":
                print("Welcome to Blue Bears")
        
        elif grade == 9:
            section = input("What is your section?")
            if section == "Emerald" :
                print("Welcome to Red Bulldogs")
            elif section == "Ruby":
                print("Welcome to Blue Bears")
        
        elif grade == 10:
            section = input("What is your section?")
            if section == "Emerald" :
                print("Welcome to Green Hornets")
            elif section == "Ruby":
                print("Welcome to Yellow Tigers")

    else:
        print("Please secure a clinic clearance")

else:
    print("Please register first")
