# Function uses the main function from binary_search.py to find the users input value and remove it from a pre-made list

# Pre-made list
marks=[58,64,72,85,91]

# Function below finds the index of the users input value
def binary_search(items, target):
    low=0
    high=len(items)-1
    while low<=high:
        mid=(low+high)//2
        if items[mid]>target:
            high=mid-1
        elif items[mid]<target:
            low=mid+1
        else:
            return mid
    return -1

# Function below uses the index found from binary_search and removes the value assigned to that index from marks
def delete_value(items, value):
    search=binary_search(items,value)
    if search==-1:
        none=(f"{value} not found")
        return none
    else:
        items.pop(search)
        return items

# Asks user for a value and then calls functions above
inp=int(input("Enter a value to remove: "))
print(delete_value(marks,inp))



# | input |     expected     |      output      | pass |
# ======================================================
# | 58    | [64, 72, 85, 91] | [64, 72, 85, 91] | Yes  |
# | 91    | [58, 64, 72, 85] | [58, 64, 72, 85] | Yes  |
# | 72    | [58, 64, 85, 91] | [58, 64, 85, 91] | Yes  |
# | 99    | 99 not found     | 99 not found     | Yes  |