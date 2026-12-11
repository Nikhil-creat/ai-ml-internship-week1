# Viva / Review Prep – Week 1
The guidelines say: *"Students should be able to explain their submitted code and results."* Be ready for these.

## Pandas & cleaning
1. **Why did you use the median to fill missing numbers?** The median is not affected by outliers, the mean is. (e.g. a study_hours value of 40 would pull the mean up.)
2. **Why the mode for categorical columns?** Mean/median make no sense for text, so the most frequent category is the safest fill.
3. **How did you find duplicates?** `df.duplicated().sum()` counts them, `df.drop_duplicates()` removes them. Found 25.
4. **What does `df.info()` tell you?** Column names, non-null counts (shows missing values), and data types.
5. **What is an outlier and how did you treat it?** A value far from the rest. `study_hours > 16` is impossible in a day, so I set it to NaN and filled it with the median.
6. **Why `.str.strip().str.title()` on gender?** The raw data had `male`, `Female ` etc., so one category was counted as several.
7. **`isnull().sum()` vs `dropna()`?** First counts missing values; second deletes rows. I preferred filling so I don't lose data.
8. **What does `describe()` show?** count, mean, std, min, quartiles, max for numeric columns.
9. **What does correlation mean?** Value from -1 to +1 showing how strongly two numeric columns move together. study_hours vs final_score is about 0.61.

## Matplotlib
10. **Which chart for which job?** Histogram = distribution, scatter = relationship of two numbers, bar = compare categories, pie = share of whole, boxplot = spread and outliers.
11. **What does the trend line in the scatter plot come from?** `np.polyfit(x, y, 1)` – a straight line (linear fit).
12. **`plt.savefig` vs `plt.show`?** savefig writes the image file, show displays it.

## Python / NumPy
13. **List vs tuple vs dict vs set?** List is mutable and ordered, tuple is immutable, dict is key-value, set is unique values only.
14. **try / except / finally?** try runs code, except handles errors, finally always runs.
15. **NumPy array vs Python list?** Arrays are faster and support vectorised maths (`a * 2`).
16. **Why synthetic data?** I generated it with `generate_dataset.py` so it contains the issues the task asks to clean. Real datasets (Titanic, etc.) are used in Week 2.
