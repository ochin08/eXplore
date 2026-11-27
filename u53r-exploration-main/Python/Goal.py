


goal = [
    "To become a Cyber Security", 
    "God", 
    "Car", 
    "Motor"
    ]

width = 36
print(width * "=")
print("GOAL".center(width))
print(width * "=")
for number, item in enumerate(goal, start=1):
    print(f"{number}. {item}")

print(width * "=")
print("Add Goal")
print("Remove Goal")
print(width * "=")