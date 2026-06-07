import pandas as pd

# Student data with Saiprasad included
data = {
    'Student_Name': ['Saiprasad', 'Aman', 'Priya', 'Rahul', 'Kiran'],
    'Mathematics': [92, 85, 90, 78, 88],
    'Science': [95, 80, 85, 75, 90],
    'English': [88, 88, 82, 80, 85]
}

df = pd.DataFrame(data)
df['Average_Marks'] = df[['Mathematics', 'Science', 'English']].mean(axis=1)
df['Total_Marks'] = df[['Mathematics', 'Science', 'English']].sum(axis=1)

print("Student Marks Data - Saiprasad's Analysis:")
print(df)
print("\nTop 3 Students:")
print(df.nlargest(3, 'Average_Marks')[['Student_Name', 'Average_Marks']])
print(f"\nClass Average: {df['Average_Marks'].mean():.2f}")
print(f"Saiprasad's Rank: {df['Average_Marks'].rank(ascending=False)[0]:.0f} out of 5")