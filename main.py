import pandas as pd

#Read CSV
df = pd.read_csv("data.csv")
print (df.to_string())

#Find class average per subject
print("\nClass Average per Subject:")
print(df[["Math","Science","English"]].mean())

#Find topper in each subject
print("\nTopper in each subject:")
for subject in ["Math","Science","English"]:
    topper = df.loc[df[subject].idxmax()]
    print(f"{subject}:{topper['Name']}({topper[subject]})")

#Add "Total Marks" and "Grade"
df["Total Marks"] = df[["Math", "Science", "English"]].sum(axis=1)

def assign_grade(total):
    if total >= 250:
        return "A"
    elif total >= 200:
        return "B"
    elif total >= 150:
        return "C"
    else:
        return "D"

df["Grade"] = df["Total Marks"].apply(assign_grade)

# 4. Export new CSV
df.to_csv("students_result.csv", index=False)

print("\nNew CSV with Total & Grade created as students_result.csv")



