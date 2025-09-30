print("Welcome to my computer quiz!")

playing = input("Do you want to play? ")

if playing.lower() != "yes":
    quit()

print("Okay! Let's play :)")
score  = 0 
 
answer = input("Whatdoes CPU stand for? ")
if answer.lower() == "central processing unit":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("A computer is an electronic device that processes data and performs tasks according to a set of instructions or programs? ")
if answer.lower() == "yes":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("What does RAM stand for? ")
if answer.lower() == "random access memoery":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("What does GPU stand for? ")
if answer.lower() == "graphics processing unit":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("Software is a set of instructions or programs that tell the computer how to perform specific tasks.r? ")
if answer.lower() == "yes":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("Hardware is the physical parts of a computer, such as the monitor, keyboard, mouse, and motherboard.? ")
if answer.lower() == "yes":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')

answer = input("The CPU processes instructions and performs calculations and operations for the computer.? ")
if answer.lower() == "yes":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
    print('Replay')

print("You got " + str(score) + " questions correct!")

print("You got " + str((score/7) * 100) + "%.")