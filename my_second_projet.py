#Robot barista 1.0
print("Welcome to NetworkChuck.Coffee!!!")

menu = ["Black Coffee", "Expresso", "Cappuccino", "Latte", "Frappuccino"]

menu.append("Green Tea")

print("What's your name? ")
name = input()
if name == "Ben" or name == "Patricia" or name == "Loki":
    evil_status = input("\nAre you the evil " + name + "? ")
    if evil_status == "Yes":
        good_deeds = int(input("\nHow many good deeds have you done today? "))
        if good_deeds < 2:
            print("\nGet out of here Evil " + name + ", you aren't welcome!")
            exit()
        else:
            print("\nI guess we can make an exception today, Evil " + name + ". Come on in.")
            order = input("\nThank you so much for coming in today " + name + ", What would you like from our menu today? Here is what we are seving.\n\n" + str(menu) + "\n>") 
    elif evil_status == "No":
        print("\nOh! so you are one of those good " + name + "s, come on in.")
        order = input("\nThank you so much for coming in today " + name + ", What would you like from our menu today? Here is what we are seving.\n\n" + str(menu) + "\n>") 
else:
    order = input("\nThank you so much for coming in today " + name + ", What would you like from our menu today? Here is what we are seving.\n\n" + str(menu) + "\n>")

if order == menu[0]:
    price = 5
elif order == menu[1]:
    price = 8
elif order == menu[2]:
    price = 10
elif order == menu[3]:
    price = 15
elif order == menu[-2]:
    price = 25    
elif order == menu[-1]:
    price = 4
else:    
    print("\nWe dont don't have that on the menu.")
    exit()

quantity = input("\nHow many " + order + "s would you like? ")
if int(quantity) <= 0:
    print("\nSorry " + name + ", We only sell to people who buy.")
    exit()

total_price = int(quantity) * price

print("Your total is: $" + str(total_price))

if int(quantity) == 1:
    print("\nThank you so much " + name + ", we will have your " + quantity + " " + order + " ready for you in a moment.")
elif int(quantity) > 1:
    print("\nThank you so much " + name + ", we will have your " + quantity + " " + order + "s ready for you in a moment.")
        

        
        
