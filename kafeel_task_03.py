# ============================================================
#  PART A: SESSION EXERCISES (from the slides)
# ============================================================

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) range(3) yields 0, 1, 2
# Prediction:
# Hi 0
# Hi 1
# Hi 2
for i in range(3):
    print("Hi", i)

# 2) i takes 1, 2, 3 -> x = 0 + 2 + 4 + 6 = 12
# Prediction: 12
x = 0
for i in range(1, 4):
    x += i * 2
print(x)

# 3) range(3, 0, -1) counts down 3, 2, 1 with no newline separator
# Prediction: 321
for i in range(3, 0, -1):
    print(i, end="")
print()

# 4) Stops immediately when ch == "d", so only "c" and "o" print
# Prediction: co
for ch in "code":
    if ch == "d":
        break
    print(ch, end="")
print()

# 5) Skips multiples of 3 (0 and 3); prints 1, 2, 4, 5 on one line
# Prediction: 1 2 4 5
for i in range(6):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()

# 6) Starts at 2, steps by +3 while less than 10 -> 2, 5, 8
# Prediction: 2 5 8
for i in range(2, 10, 3):
    print(i, end=" ")
print()


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

count = 1
while count <= 5:  # Bug 1 (SyntaxError): missing colon ':' at end of while statement
    print(count)
    count += 1  # Bug 2 (logic/infinite loop): count was never incremented

total = 0  # Bug 3 (logic): total was reset to 0 inside the loop instead of before it
for i in range(1, 6):  # Bug 4 (logic): range(1, 5) stopped at 4 instead of including 5
    total += i

print("Sum of 1 to 5:", total)


# ------------------------------------------------------------
# Exercise 3: Number guessing game
# ------------------------------------------------------------

import random

secret = random.randint(1, 10)
tries = 0

while True:
    guess = int(input("Guess (1-10): "))
    tries += 1

    if guess == secret:
        print(f"Correct! You took {tries} tries")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")


# ============================================================
#  PART B: TASKS
# ============================================================

# ------------------------------------------------------------
# Task 1: Multiplication table
# ------------------------------------------------------------

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) i values are 1, 2, 3 -> squares are 1, 4, 9
# Prediction: 1 4 9
for i in range(1, 4):
    print(i * i, end=" ")
print()

# 2) i values are 0, 3, 6, 9 -> sum is 18
# Prediction: 18
total = 0
for i in range(0, 10, 3):
    total += i
print(total)

# 3) Prints 3, 2, 1 on separate lines until n reaches 0
# Prediction:
# 3
# 2
# 1
n = 3
while n > 0:
    print(n)
    n -= 1

# 4) Skips "o" each time it appears in "loop" -> prints "lp"
# Prediction: lp
for ch in "loop":
    if ch == "o":
        continue
    print(ch, end="")
print()

# 5) Outer loop runs 5 times * inner loop runs 2 times = 10 iterations
# Prediction: 10
count = 0
for i in range(5):
    for j in range(2):
        count += 1
print(count)

# 6) Starts at 5, steps by -2 while greater than 0 -> 5, 3, 1
# Prediction: 5 3 1
for i in range(5, 0, -2):
    print(i, end=" ")
print()


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

total = 0
for i in range(1, 11):  # Bug 1 (SyntaxError): missing colon ':' and Bug 2 (logic): range(1, 10) missed 10
    if i % 2 == 0:  # Bug 3 (SyntaxError): used '=' assignment instead of '==' equality comparison
        total += i

print("Sum of even numbers 1-10:", total)

count = 10
while count > 0:
    print(count)
    count -= 1  # Bug 4 (logic/infinite loop): count was not decremented toward 0


# ------------------------------------------------------------
# Task 4: Character counter
# ------------------------------------------------------------

sentence = input("Sentence: ")
vowels = 0
digits = 0
spaces = 0

for ch in sentence:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print(f"Vowels: {vowels}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option C (Public Policy / E-Governance):
# Repeated calculation of citizen service portal processing times across
# multiple district offices to find the total and average turnaround in days.

num_offices = int(input("Enter number of district offices: "))
total_days = 0

for office_num in range(1, num_offices + 1):
    days = float(input(f"Enter average processing days for Office {office_num}: "))
    total_days += days

average_days = total_days / num_offices
print(f"Total processing days across {num_offices} offices: {total_days}")
print(f"Average turnaround time: {average_days:.2f} days")