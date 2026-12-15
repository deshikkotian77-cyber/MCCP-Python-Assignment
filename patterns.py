# Q2. Nested loops: multiplication tables from 1 to 10 as a neat grid

print("Multiplication Tables (1 to 10)\n")

# Header row
print("    ", end="")
for j in range(1, 11):
    print(f"{j:4}", end="")
print()
print("    " + "-" * 40)

# Outer loop = rows, inner loop = columns
for i in range(1, 11):
    print(f"{i:2} |", end="")
    for j in range(1, 11):
        print(f"{i * j:4}", end="")
    print()
