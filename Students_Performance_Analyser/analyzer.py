import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\hp\OneDrive\Desktop\ABINAYA\PROJECTS\Python_Developer\Students_Performance_Analyser\students.csv"
)
# Calculate Total Marks
df["Total"] = df["Maths"] + df["Science"] + df["English"]

# Calculate Percentage
df["Percentage"] = (df["Total"] / 300) * 100

# Grade Assignment
def grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "Fail"

df["Grade"] = df["Percentage"].apply(grade)

# Rank Students
df["Rank"] = df["Percentage"].rank(
    ascending=False,
    method="min"
).astype(int)

print("\n===== STUDENT PERFORMANCE REPORT =====\n")
print(df[[
    "StudentID",
    "Name",
    "Total",
    "Percentage",
    "Grade",
    "Rank"
]])

# Top Performer
topper = df.loc[df["Percentage"].idxmax()]

print("\n===== TOP PERFORMER =====")
print(f"Name: {topper['Name']}")
print(f"Percentage: {topper['Percentage']:.2f}%")

# Subject Statistics
print("\n===== SUBJECT STATISTICS =====")

print(f"Maths Average   : {df['Maths'].mean():.2f}")
print(f"Science Average : {df['Science'].mean():.2f}")
print(f"English Average : {df['English'].mean():.2f}")

# Failed Students
failed = df[df["Grade"] == "Fail"]

print("\n===== FAILED STUDENTS =====")

if len(failed) == 0:
    print("No Failed Students")
else:
    print(failed[["Name", "Percentage"]])

# Save Report
df.to_csv("student_report.csv", index=False)

print("\nReport saved as student_report.csv")