import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Setup: Creating a sample student.csv file for testing ---
student_data = """Name,Roll Number,Study Hours,Marks
Alice,101,4.5,78
Bob,102,2.0,55
Charlie,103,6.5,88
David,104,3.0,65
Emma,105,7.0,92
Frank,106,1.5,45
Grace,107,5.5,82"""

if not os.path.exists('student.csv'):
    with open('student.csv', 'w') as f:
        f.write(student_data)
# -------------------------------------------------------------

# 1. Read the CSV file into a Pandas DataFrame
df = pd.read_csv('student.csv')

# 2. Display the first five records and dataset information
print("--- First 5 Records ---")
print(df.head())
print("\n--- Dataset Information ---")
df.info()

# 3. Calculate the average, maximum, and minimum marks
print("\n--- Marks Statistics ---")
print(f"Average Marks: {df['Marks'].mean():.2f}")
print(f"Maximum Marks: {df['Marks'].max()}")
print(f"Minimum Marks: {df['Marks'].min()}")

# 4. Identify students who scored more than 75 marks
print("\n--- Students scoring more than 75 marks ---")
high_scorers = df[df['Marks'] > 75]
print(high_scorers[['Name', 'Marks']])

# --- Visualizations ---

# 5. Generate a bar chart showing marks obtained by each student
plt.figure(figsize=(8, 4))
plt.bar(df['Name'], df['Marks'], color='skyblue')
plt.title('Marks Obtained by Each Student')
plt.xlabel('Student Name')
plt.ylabel('Marks')
plt.show()

# 6. Generate a histogram showing the distribution of student marks
plt.figure(figsize=(8, 4))
plt.hist(df['Marks'], bins=5, color='lightgreen', edgecolor='black')
plt.title('Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Number of Students')
plt.show()

# 7. Generate a scatter plot showing relationship between study hours and marks
plt.figure(figsize=(8, 4))
plt.scatter(df['Study Hours'], df['Marks'], color='purple')
plt.title('Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()