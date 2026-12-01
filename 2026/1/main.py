from functools import reduce

with open("input.txt", "r") as f:
    lines: list[str] = f.read().splitlines()

the_nums = set(lines)

# store a mapping of numbers to their count
count: dict[int, int] = {}

# iterate over each number and take a note of how many times it appears
for number in lines:
    numAsInt = int(number)
    if numAsInt not in count:
        count[numAsInt] = 0
    if numAsInt in count:
        count[numAsInt] += 1

# gather up the most common keys and get the password
sorted_values = sorted(count.items(), key=lambda item: item[1], reverse=True)
keys_to_multiply: set[int] = [item[0] for item in sorted_values[0:3]]
password: int = reduce(lambda res, current: res * current, keys_to_multiply)

print(password)
