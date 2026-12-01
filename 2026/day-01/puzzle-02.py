input = []
with open("input.txt", "r") as file:
    for line in file:
        input.append(line.strip())

count = {}

for num in input:
    if num in count.keys():
        count[num] += 1
    else:
        count[num] = 1

result = sorted(count, key=lambda k: count[k], reverse=True)

least_frequent = result[-3:]

final = 1
for i in least_frequent:
    final *= int(i)

print(final)
