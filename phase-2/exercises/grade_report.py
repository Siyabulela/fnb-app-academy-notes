students = [
    {
        "name": "Sandile",
        "maths": 13,
        "english": 44,
        "science": 26,
    },
    {
        "name": "Thabisa",
        "maths": 99,
        "english": 100,
        "science": 99,
    },
    {
        "name": "Andile",
        "maths": 49,
        "english": 77,
        "science": 69,
    },
    {
        "name": "Sibongokuhle",
        "maths": 35,
        "english": 48,
        "science": 87,
    },
    {
        "name": "Lindiwe",
        "maths": 62,
        "english": 58,
        "science": 71,
    },
]

results = []

for student in students:
    average = round((student["maths"] + student["english"] + student["science"]) / 3, 2)

    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    status = "Fail" if grade == "F" else "Pass"

    results.append({
        "name": student["name"],
        "average": average,
        "grade": grade,
        "status": status,
    })

class_average = round(sum(r["average"] for r in results) / len(results), 2)
highest = results[0]
lowest = results[0]

for r in results:
    if r["average"] > highest["average"]:
        highest = r
    if r["average"] < lowest["average"]:
        lowest = r

print("=====================================")
print("           CLASS GRADE REPORT")
print("=====================================")

for r in results:
    print(f"{r['name']:<15} Avg: {r['average']:<6} Grade: {r['grade']:<2} Status: {r['status']}")

print("-------------------------------------")
print(f"Class average: {class_average}")
print(f"Highest average: {highest['name']} ({highest['average']})")
print(f"Lowest average: {lowest['name']} ({lowest['average']})")
print("=====================================")

while True:
    query = input("\nSearch for a student by name (or type 'quit' to exit): ").strip()

    if query.lower() == "quit":
        print("Goodbye!")
        break

    if query == "":
        continue

    found = False
    for r in results:
        if r["name"].lower() == query.lower():
            print(f"Name: {r['name']}")
            print(f"Average: {r['average']}")
            print(f"Grade: {r['grade']}")
            print(f"Status: {r['status']}")
            found = True
            break

    if not found:
        print(f"No student named '{query}' found. Try again.")
