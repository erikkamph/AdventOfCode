lines = []

with open('input.txt') as f:
    lines = f.readlines()

def occurrence(item: tuple[int, int]):
    return item[1]

numbers = [int(i) for i in lines]
occurrences = [(n, numbers.count(n)) for n in numbers]
occurrences.sort(
    key=occurrence,
    reverse=True
)

unique = []
for n in occurrences:
    if n in unique:
        continue

    unique.append(n)

print("Most common and unique numbers: ", unique[:3])
most = unique[0][0]

for n in unique[1:3]:
    most *= n[0]

print(f"Answer part 1: {most}")
unique = unique[::-1]
print(f"Least common and unique numbers: {unique[:3]}")

least = unique[0][0]

for n in unique[1:3]:
    least *= n[0]

print(f"Answer part 2: {least}")