with open("input.txt") as file:
    input = file.read().strip()

base = "roygbv"
base_arranged = list(reversed(base))[: len(base) - 1]
base_arranged.insert(0, base[:1])


def input_sort(e):
    return base_arranged.index(e)


input_sorted = list(input)
input_sorted.sort(key=input_sort)

isEnd = False
isFirst = True
input_index = 0
total = 0
counter = 0
while not isEnd:
    for a in base:
        if isFirst:
            isFirst = False
            continue
        counter += 1
        if a == input_sorted[input_index]:
            total += counter
            counter = 0
            if input_index + 1 == len(input_sorted):
                isEnd = True
            else:
                input_index += 1

print(total)
