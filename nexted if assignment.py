score=int(input("enter your score:"))

if score>= 50:
    print("You passed!")
    if score>= 90:
        print("Grade: A - excellent!")
    else:
        if score>= 75:
            print("Grade: B - Good job!")
        else:
            if score>= 60:
                print("Grade: C - keep it up!")
            else:
                print("Grade: D - you can do better.")
else:
    print("You failed. please try again.")