import pandas as pd

# Load the Excel file
df = pd.read_excel('timetable.xlsx')

# Remove '-1', '-2', etc., from the 'Section' column
df['Section'] = df['Section'].str.replace(r'-\d+', '', regex=True)

# Save the updated DataFrame back to Excel
df.to_excel('updated_timetable.xlsx', index=False)