# The goal of this file is to 
# take the input and find the top 3
# most occurred numbers in the list
# and multiply them together.
# Author: Aidan Gray 12/01/2026


with open("./input.txt", "r", encoding="utf-8") as f:
    content = f.read()
inputArr = content.split("\n")

# Find the max number of items in an array we'll need
# print(max(inputArr))
array = [0] * int(max(inputArr))
for i in range(0, len(inputArr)):
    # print(int(inputArr[i]))
    array[int(inputArr[i]) - 1] += 1

while(0 in array):
    array[array.index(0)] = 10000
top3 = sorted(array, reverse=False)[:3]
first = array.index(top3[0]) + 1
array[array.index(top3[0])] = 0
second = array.index(top3[1]) + 1
array[array.index(top3[1])] = 0
third = array.index(top3[2]) + 1
array[array.index(top3[2])] = 0
print(top3)
print(f"Product of top 3: {first} * {second} * {third}")
print(f"Product of top 3: {first * second * third}")
print("Done")

print([0] * 10)