f = open("report.txt", "w")
f.write("Students\t\tMarks")
f.close()
print("File created!")

with open("report.txt", "w") as f:
    f.write("Rahul\t\t90")
    f.write("\nPriya\t\t80")
    f.write("\nRohan\t\t70")
    f.write("\nSneha\t\t95")
    f.write("\nAmit\t\t60")
    f.close()
print("Data Added!")

f.read("report.txt", "r")
if marks < 80:
    print(f"Students: {Students}")