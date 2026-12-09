# Learning to use text in .csv as functional data      (marks.csv)

# Adds all values (marks)
total=0

# Counts the amount of values
count=0

# Keeps track of the highest score per loop
best=0

# The loop below gets the names and values from marks.csv and uses it to get the higest mark and the average mark
with open("marks.csv")as f:
    next(f)
    print("Marks:")
    for line in f:
        parts=line.strip().split(",")
        print(parts[0], int(parts[1]))
        values=int(parts[1])
        if values>best:
            best=values
            name=parts[0]
        total=total+values
        count=count+1
    average=total/count

print(f"Average: {average}")

print(f"Top: {name} with {best}")

# |Expected                                                    |Output                                                      |Pass|
# |Marks:  (name and scores)   Average: 74.0   Top: Mia with 91|Marks:  (name and scores)   Average: 74.0   Top: Mia with 91|Yes |