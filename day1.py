from pathlib import Path

path = Path(__file__).parent / "day1_data.txt"
with path.open() as f:
    numbers = [int(line) for line in f if line.strip()]

# Count how many times each number appears
counts = {}
for num in numbers:
    counts[num] = counts.get(num, 0) + 1

# Work on copies so each selection starts from the full set of counts
top_counts = dict(counts)
bottom_counts = dict(counts)

# Pick the 3 numbers with the highest counts
top_three = []
for _ in range(3):
    best = None
    for num in top_counts:
        if best is None or top_counts[num] > top_counts[best]:
            best = num
    if best is not None:
        top_three.append(best)
        del top_counts[best]

# Pick the 3 numbers with the lowest counts
bottom_three = []
for _ in range(3):
    low_best = None
    for low_num in bottom_counts:
        if low_best is None or bottom_counts[low_num] < bottom_counts[low_best]:
            low_best = low_num
    if low_best is not None:
        bottom_three.append(low_best)
        del bottom_counts[low_best]

product = 1
for num in top_three:
    product *= num

low_product = 1
for low_num in bottom_three:
    low_product *= low_num

print("Multiplication of highest occurring numbers: ", product)
print("Multiplication of lowest occurring numbers: ", low_product)
