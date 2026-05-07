# Solutions: Step 2 - Control Flow

print("=" * 50)
print("SOLUTION 1: Age Checker")
print("=" * 50)
age = int(input("Enter your age: "))
if age < 13:
    print("You're a child")
elif age < 20:
    print("You're a teenager")
elif age <= 65:
    print("You're an adult")
else:
    print("You're a senior")

print("\n" + "=" * 50)
print("SOLUTION 2: Multiplication Table for 7")
print("=" * 50)
for i in range(1, 11):
    print(f"7 * {i} = {7 * i}")

print("\n" + "=" * 50)
print("SOLUTION 3: Sum of Numbers")
print("=" * 50)
n = int(input("Enter a number: "))
total = 0
i = 1
while i <= n:
    total += i
    i += 1
print(f"Sum of 1 to {n} = {total}")

print("\n" + "=" * 50)
print("SOLUTION 4: Even Numbers 1-20")
print("=" * 50)
for num in range(1, 21):
    if num % 2 == 0:
        print(num)

print("\n" + "=" * 50)
print("SOLUTION 5: Password Validator")
print("=" * 50)
while True:
    password = input("Enter password (min 8 chars): ")
    if len(password) >= 8:
        print("Password accepted!")
        break
    else:
        print("Password too short, try again")

print("\n" + "=" * 50)
print("SOLUTION 6: Number Guessing Game")
print("=" * 50)
secret = 7
while True:
    guess = int(input("Guess the secret number: "))
    if guess < secret:
        print("Too low, try again")
    elif guess > secret:
        print("Too high, try again")
    else:
        print("Correct! You win!")
        break
