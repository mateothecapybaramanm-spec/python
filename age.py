age =int( input("enter your age"))
has_ticket = input("do you have a ticket true/false")

if age >= 10 and has_ticket:
    print("you can enter the park")

if age < 5 or has_ticket:
    print("you will get a discount")