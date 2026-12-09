# Binary search

# function below finds index of given number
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

values=[58, 64, 72, 85, 91]

index=binary_search(values, 70)

if index>=0:
    print(f"index={index} value={values[index]}")
else:
    print(f"Number not found")

# |input|    expected    |     output     |pass|
# =============================================
# | 58  |index=0 value=58|index=0 value=58|Yes |
# | 91  |index=4 value=91|index=4 value=91|Yes |
# | 70  |Number not found|Number not found|Yes |
# | 10  |Number not found|Number not found|Yes |