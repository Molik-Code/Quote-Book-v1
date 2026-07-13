'''
📖 Quote Book v1

Features

========== QUOTE BOOK ==========

1. Add Quote
2. View Quotes
3. Exit
Requirements
User can add quotes.
Save them in quotes.txt.
View all quotes.
Exit.

That's it.
'''
while True:
    print("\n========== QUOTE BOOK ==========")
    features = "1. Add Quote\n2. View Quotes\n3. Exit"
    print(features)
    choice = int(input("Enter your choice (1/2/3): "))
    if choice == 1:
        Quotes = input("Enter Quote: ")
        with open("quotes.txt","a") as f:
            f.write(Quotes +"\n")
            print("Quote Saved Successfully")
    elif choice == 2:
        with open("quotes.txt","r") as f:
            data = f.read()
            print(data) 
    elif choice == 3:
        print("Thank You")
        break
    else:
        print("Invalid Choice")               
