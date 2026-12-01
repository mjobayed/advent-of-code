count = {}
with open("input.txt", "r") as file:
    for line in file:
        num = line.strip()
        if num in count.keys():
            count[num] += 1
        else:
            count[num] = 1

result = 1
for num in sorted(count, key=lambda k: count[k], reverse=True)[-3:]:
    result *= int(num)

print(result)
