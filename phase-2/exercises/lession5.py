# Countdoen using while
print("------While Loop-------")
count = 4

while count > 0:
    print(count)
    count = count - 1

print("Loop complete")

# -------------------
# For loop
print("------For Loop-------")
for rep in range(1,4):
    print(f"This is rep number {rep}")


print("------Task-------")

answer = input("Enter a secret word: ")

secret = "Andile"
i = 1

while answer != secret:
    answer = input(f"Try {i}. Wrong answer, enter a secret word: ")
    i = i + 1

print(f"Congratulation, you got the answer {secret} after {i} tries")
