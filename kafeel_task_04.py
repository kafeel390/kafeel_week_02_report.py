# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 04: Lists & Tuples (Session 04)
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) nums = [3, 1, 2]; nums.append(5); print(nums)
# Prediction: [3, 1, 2, 5]
nums = [3, 1, 2]
nums.append(5)
print("1)", nums)

# 2) print([10, 20, 30, 40][1:3])
# Prediction: [20, 30]
print("2)", [10, 20, 30, 40][1:3])

# 3) a = [1, 2]; b = a; b.append(3); print(a)
# Prediction: [1, 2, 3] (b references the same list object as a)
a = [1, 2]
b = a
b.append(3)
print("3)", a)

# 4) x = [5, 2, 8]; print(x.sort())
# Prediction: None (list.sort() sorts in-place and returns None)
x = [5, 2, 8]
print("4)", x.sort())

# 5) t = (5,); print(type(t))
# Prediction: <class 'tuple'> (trailing comma creates a single-element tuple)
t = (5,)
print("5)", type(t))

# 6) print(len([[1, 2], [3, 4]]))
# Prediction: 2 (two inner lists are the top-level elements)
print("6)", len([[1, 2], [3, 4]]))


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

marks = [72, 95, 64]

# Bug 1: list.append() takes only one argument -> call append() twice (or use extend())
marks.append(88)
marks.append(50)

# Bug 2: after adding 2 items, marks has 5 elements (indices 0..4), so marks[5] raises IndexError -> use marks[-1]
print("Last:", marks[-1])

# Bug 3: list.sort() returns None -> use sorted(marks) to get a new sorted list (or sort in-place then print marks)
best = sorted(marks)
print("Sorted:", best)

# Bug 4: tuples are immutable, so point[0] = 5 raises TypeError -> create a new tuple instead
point = (3, 4)
point = (5, point[1])
print("Updated point:", point)


# ------------------------------------------------------------
# Exercise 3: To-do list manager
# ------------------------------------------------------------

todo_list = []

while True:
    print("\n1) Add  2) Remove  3) Show  4) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        task = input("Task: ").strip()
        todo_list.append(task)
    elif choice == "2":
        task = input("Task to remove: ").strip()
        if task in todo_list:
            todo_list.remove(task)
        else:
            print("That task is not in the list.")
    elif choice == "3":
        for index, task in enumerate(todo_list, start=1):
            print(f"{index}. {task}")
    elif choice == "4":
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: List explorer
# ------------------------------------------------------------

raw_numbers = input("Enter 5 numbers: ").split()
numbers_list = []

for item in raw_numbers:
    numbers_list.append(int(item))

sorted_numbers = sorted(numbers_list)
total = sum(numbers_list)
average = total / len(numbers_list)
largest = max(numbers_list)
smallest = min(numbers_list)

print(f"Sorted : {sorted_numbers}")
print(f"Sum    : {total}")
print(f"Average: {average}")
print(f"Largest: {largest}")
print(f"Smallest: {smallest}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) print([1, 2, 3] * 2)
# Prediction: [1, 2, 3, 1, 2, 3]
print("1)", [1, 2, 3] * 2)

# 2) x = [4, 7, 1]; x.insert(1, 9); print(x)
# Prediction: [4, 9, 7, 1]
x = [4, 7, 1]
x.insert(1, 9)
print("2)", x)

# 3) y = [1, 2, 2, 3]; y.remove(2); print(y)
# Prediction: [1, 2, 3] (remove() deletes only the first matching value)
y = [1, 2, 2, 3]
y.remove(2)
print("3)", y)

# 4) print(sorted([3, 1, 2], reverse=True))
# Prediction: [3, 2, 1]
print("4)", sorted([3, 1, 2], reverse=True))

# 5) a, b, c = (1, 2, 3); print(b)
# Prediction: 2
a, b, c = (1, 2, 3)
print("5)", b)

# 6) print(" ".join(["Code", "Start"]))
# Prediction: Code Start
print("6)", " ".join(["Code", "Start"]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

names = ["ali", "sara", "omar"]

# Bug 1: lists use .append() (not .add(), which belongs to sets)
names.append("zara")

# Bug 2: range(len(names) + 1) goes one step past the last index -> use range(len(names))
for i in range(len(names)):
    print(names[i].title())

# Bug 3: list items are lowercase "sara", so "Sara" raises ValueError -> remove "sara"
names.remove("sara")

# Bug 4: missing closing parenthesis on print("Total:", len(names)) -> add ')'
print("Total:", len(names))


# ------------------------------------------------------------
# Task 4: Remove duplicates (without sets)
# ------------------------------------------------------------

numbers = [3, 7, 3, 9, 7, 1, 3]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)


# ------------------------------------------------------------
# Task 5: Your field (Option A: Codons)
# ------------------------------------------------------------

dna_seq = input("Enter a DNA sequence (e.g. ATGGCCTAA): ").strip().upper()
codons = []

for i in range(0, len(dna_seq) - 2, 3):
    codons.append(dna_seq[i:i + 3])

print(f"{codons} -> {len(codons)} codons")