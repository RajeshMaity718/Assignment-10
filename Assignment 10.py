import pandas as pd

# ==================================================
# Task 1: Pandas Series Basics
# ==================================================

marks = pd.Series([78, 85, 90, 66, 72])

print("Series Values:")
print(marks)

print("\nIndex:")
print(marks.index)

print("\nData Type:")
print(marks.dtype)

print("\nFirst Element:")
print(marks[0])

print("\nLast Two Elements:")
print(marks[-2:])


# ==================================================
# Task 2: Mathematical Operations on Series
# ==================================================

print("\nAdd 5 Grace Marks:")
print(marks + 5)

print("\nSubtract 2 Marks:")
print(marks - 2)

print("\nMultiply by 1.05:")
print(marks * 1.05)

print("\nDivide by 2:")
print(marks / 2)


# ==================================================
# Task 3: Python Functionalities on Series
# ==================================================

print("\nMaximum Marks:", marks.max())
print("Minimum Marks:", marks.min())
print("Sum of Marks:", marks.sum())
print("Mean Marks:", marks.mean())

# Pass/Fail Check
passed = marks.apply(lambda x: x >= 70)

print("\nPassed Students:")
print(passed)

print("\nNumber of Students Passed:")
print(passed.sum())


# ==================================================
# Task 4: Create a DataFrame
# ==================================================

students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

df = pd.DataFrame(students)

print("\nFirst 3 Rows:")
print(df.head(3))

print("\nLast 2 Rows:")
print(df.tail(2))

print("\nShape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)


# ==================================================
# Task 5: Important DataFrame Functions
# ==================================================

print("\nDataFrame Info:")
print(df.info())

print("\nDescribe:")
print(df.describe())

print("\nHead:")
print(df.head())

print("\nTail:")
print(df.tail())

# Sort by Marks Descending
sorted_df = df.sort_values(by='Marks', ascending=False)

print("\nSorted DataFrame:")
print(sorted_df)

# Reset Index
sorted_df = sorted_df.reset_index(drop=True)

print("\nAfter Reset Index:")
print(sorted_df)


# ==================================================
# Task 6: Filtering & Conditional Selection
# ==================================================

print("\nStudents Scoring More Than 75:")
print(df[df['Marks'] > 75])

print("\nStudents Belonging to Math:")
print(df[df['Subject'] == 'Math'])

average_marks = df['Marks'].mean()

print("\nStudents Scoring Above Average:")
print(df[df['Marks'] > average_marks])

print("\nFailed Students (Marks < 70):")
print(df[df['Marks'] < 70])


# ==================================================
# Task 7: Grouping & Basic Analysis
# ==================================================

print("\nAverage Marks Per Subject:")
print(df.groupby('Subject')['Marks'].mean())

print("\nCount of Students Per Subject:")
print(df.groupby('Subject')['Name'].count())

print("\nMaximum Marks Per Subject:")
print(df.groupby('Subject')['Marks'].max())


# ==================================================
# Task 8: Pandas Plotting
# ==================================================

# Bar Graph
df.plot(x='Name', y='Marks', kind='bar',
        title='Student Names vs Marks')

# Line Graph
df['Marks'].plot(kind='line',
                 title='Marks Line Graph')

# Histogram
df['Marks'].plot(kind='hist',
                 title='Marks Histogram')


# ==================================================
# Task 9: Mini Use Case - Sales Data Analysis
# ==================================================

sales = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'Revenue': [1200, 1500, 900, 2000, 1800]
}

sales_df = pd.DataFrame(sales)

print("\nTotal Revenue:")
print(sales_df['Revenue'].sum())

print("\nAverage Daily Revenue:")
print(sales_df['Revenue'].mean())

highest_day = sales_df.loc[
    sales_df['Revenue'].idxmax(), 'Day'
]

print("\nDay with Highest Revenue:")
print(highest_day)

avg_revenue = sales_df['Revenue'].mean()

print("\nDays with Revenue Greater Than Average:")
print(sales_df[sales_df['Revenue'] > avg_revenue])

# Revenue vs Day Plot
sales_df.plot(x='Day',
              y='Revenue',
              kind='line',
              title='Revenue vs Day')
