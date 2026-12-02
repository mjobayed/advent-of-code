with open("input.txt") as file:
    input = file.read().strip()

base = "roygbv"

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
        if a == input[input_index]:
            total += counter
            counter = 0
            if input_index + 1 == len(input):
                isEnd = True
            else:
                input_index += 1

print(total)
