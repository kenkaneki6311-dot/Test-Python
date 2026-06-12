set = {"C++", "Python", "Java", "C++", "Python"}
set1 = {"Java", "C++", "JavaScript"}

print("Union:", set.union(set1))
print("Intersection:", set.intersection(set1))
print("Difference:", set1-set)

#Tuples
City = ["Delhi", "Goa", "Bihar", "Delhi", "pune"]
print("Occurence:", City.count("Delhi"))
print("Index:", City.index("Goa"))

try:
    City[0] = "Mumbai"
except:
    print("Mumbai doesn't exist")