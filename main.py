x = 0
print("------Welcome To KBC------")
print("Question1. In what year did india gain independence?")
print("\n1. 1985\n2. 1987\n3. 1943\n4. 1947")
ans1 = input("Enter your choice: ")
if ans1 == "4" :
    print("Correct answer")
    x += 1000
    print(f"you won {x} rupees")
elif ans1 in ["1","2","3"]:
    print("Wrong answer")
else:
    print("Invalid choice!")
print("Do you want to play next question")
choice = input("Enter your choice(yes/no): ").lower()
if choice == "yes":
    print("ok")
else:
    print("Thanks for playing ")
    if ans1 == "4":
        print(f"Congratulation you won{x+x} rupees")
        exit()

print("Question2. Which city is known as pink city of india?")
print("1. Banglore\n2. Maysore \n3. Jaipur\n4. Ayodhya")
ans2 = input("Enter your choice: ")
if ans2 == "3" :
    print("Correct answer")
    x += 1000
    print(f"you won {x} rupees")
elif ans2 in ["1","2","4"]:
    print("Wrong answer")
else:
    print("Invalid choice!")
print("Do you want to play next question")
choice = input("Enter your choice(yes/no): ").lower()
if choice == "yes":
    print("ok")
else:
    print("Thanks for playing ")
    if ans2 == "3":
        x+=1000
        print(f"Congratulation you won{x} rupees")
        exit()

print("Question3. Who wrote india's National Anthem?")
print("1. Rabindranath Tagore\n2. Lal Bahadur Shastri\n3. Chetan Bhagat\n4. RK Narayan")
ans3 = input("Enter your choice: ")
if ans3 == "1" :
    print("Correct answer")
    x += 1000
    print(f"you won {x} rupees")
elif ans3 in ["3","2","4"]:
    print("Wrong answer")
else:
    print("Invalid choice!")
print("Do you want to play next question")
choice = input("Enter your choice(yes/no): ").lower()
if choice == "yes":
    print("ok")
else:
    print("Thanks for playing ")
    if ans3 == "3":
        x+=1000
        print(f"Congratulation you won{x+x} rupees")
        exit()

