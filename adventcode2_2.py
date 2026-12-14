# Given the input txt file we have to determine how far the robot has traveled
order = {
    "r":6,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
    }
dist = {
    "rr": 6,
    "ro": 1,
    "ry": 2,
    "rg": 3,
    "rb": 4,
    "rv": 5,
    "oo": 6,
    "oy": 1,
    "og": 2,
    "ob": 3,
    "ov": 4,
    "or": 5,
    "yy": 6,
    "yg": 1,
    "yb": 2,
    "yv": 3,
    "yr": 4,
    "yo": 5,
    "gg": 6,
    "gb": 1,
    "gv": 2,
    "gr": 3,
    "go": 4,
    "gy": 5,
    "bb": 6,
    "bv": 1,
    "br": 2,
    "bo": 3,
    "by": 4,
    "bg": 5,
    "vv": 6,
    "vr": 1,
    "vo": 2,
    "vy": 3,
    "vg": 4,
    "vb": 5,
    }

def _order(e):
    return order[e]
# Read the input and don't forget to close
f = open("input_2.txt")
arr = f.read()
f.close()

# Sort the array
arr = list(arr)
print(arr[0:3])
arr.sort(reverse=True, key=_order)

# Create a file to check for errors
with open("input2_2.txt", "w") as f:
    f.write(str(arr))

# set up total dist
total_dist = 0

# You start at r so you have to add r + the first location
total_dist += dist['r'+arr[0]]
for i in range(0, len(arr) - 1):
#     print(arr[i:i+2])
    total_dist += dist[arr[i] + arr[i+1]]
print(total_dist)