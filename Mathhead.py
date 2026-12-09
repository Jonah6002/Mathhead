import numpy as np

print("=== Math Tutor ===")
print("Choose a difficulty:")
print("1. Easy")
print("2. Medium")
print("3. Hard")

difficulty = input("Enter your choice (1-3): ")

if difficulty == "1":
    min_num, max_num = 1, 10
elif difficulty == "2":
    min_num, max_num = 1, 50
elif difficulty == "3":
    min_num, max_num = 1, 100
else:
    print("Invalid choice. Defaulting to Easy.")
    min_num, max_num = 1, 10

score = 0

print("\nAnswer questions until you get one wrong!")

while True:
    operation = np.random.choice(["+", "-", "*", "/"])

    if operation == "+":
        a, b = np.random.randint(min_num, max_num + 1, size=2)
        correct = a + b

    elif operation == "-":
        a, b = np.random.randint(min_num, max_num + 1, size=2)

        if a < b:
            a, b = b, a

        correct = a - b

    elif operation == "*":
        a, b = np.random.randint(min_num, max_num + 1, size=2)
        correct = a * b

    else:  # Division
        b = np.random.randint(min_num, max_num + 1)
        correct = np.random.randint(min_num, max_num + 1)
        a = b * correct

    print(f"\nWhat is {a} {operation} {b}?")

    try:
        answer = int(input("Answer: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if answer == correct:
        score += 1
        print(f"✅ Correct! Current streak: {score}")
    else:
        print("❌ Incorrect!")
        print(f"The correct answer was {correct}.")
        print(f"Final streak: {score}")
        break
