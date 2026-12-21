# This function takes a users input and ranks it inside a pre-made list from lowest to highest

# The list:
marks=[58,64,85,91]

# Function below determines what index the input value should be at for the next function
def position(values, val):
    for i in range(len(values)):
        if values[i]>=val:
            return i
    return len(values)

# Function below uses the index from previous function to insert/append the input value user has given
def insert_sorted(items, value):
    current=position(items, value)
    items.insert(current,value)
    return items

# Lines below asks user for a integer and then calls the function above
inp=int(input("Add a value: "))
print(insert_sorted(marks,inp))




# | input |     expected         |        output        | pass |
# ==============================================================
# | 50    | [50, 58, 64, 85, 91] | [50, 58, 64, 85, 91] | Yes  |
# | 72    | [58, 64, 72, 85, 91] | [58, 64, 72, 85, 91] | Yes  |
# | 95    | [58, 64, 85, 91, 95] | [58, 64, 85, 91, 95] | Yes  |
# | 64    | [58, 64, 64, 85, 91] | [58, 64, 64, 85, 91] | Yes  |