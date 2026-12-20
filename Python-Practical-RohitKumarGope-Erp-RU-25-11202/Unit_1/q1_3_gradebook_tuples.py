# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 1
# Question: 1.3

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


def main():
    n = int(input("Number of students: "))
    students = ()
    for i in range(n):
        print(f"--- Student {i + 1} ---")
        roll = int(input("Roll no: "))
        name = input("Name: ")
        marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): ")) for j in range(4))
        students += ((roll, name, marks),)

    results = ()
    for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results += ((roll, name, total, pct, grade(pct)),)

    print(f"\n{'Roll':<6}{'Name':<15}{'Total':>8}{'Pct':>9}{'Grade':>7}")
    print("-" * 45)
    for roll, name, total, pct, g in results:
        print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>8.2f}%{g:>7}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for j in range(4):
        avg = sum(s[2][j] for s in students) / n
        print(f"  Subject {j + 1}: {avg:.2f}")

    passed_all = sum(1 for s in students if all(m >= 40 for m in s[2]))
    print(f"\nStudents passing all subjects (>=40): {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("Ranked names:", ranked)


if __name__ == "__main__":
    main()
