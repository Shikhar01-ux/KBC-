X = 1000
print("------Welcome To KBC------")
print("Question1. In what year did india gain independence?")
print("\n1. 1985\n2. 1987\n3. 1943\n4. 1947")
ans1 = int(input("Enter your choice: "))
if ans1 == 4 :
    print("Correct answer")
    print(f"you won {X} rupees")
elif ans1 == 1 and ans1 == 2 and ans1 == 3:
    print("Wrong answer")
else:
    print("Invalid choice!")

    