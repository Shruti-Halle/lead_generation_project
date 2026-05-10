import pandas as pd
from datetime import datetime
import os

# -----------------------------
# Load CSV Dataset
# -----------------------------

input_file = "synthetic_leads.csv"

df = pd.read_csv(input_file)

# -----------------------------
# Data Cleaning
# -----------------------------

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Handle missing values
df.fillna("Not Available", inplace=True)

# Remove extra spaces
df["Name"] = df["Name"].str.strip()

# -----------------------------
# Generate Professional Emails
# -----------------------------

def generate_email(name, website):

    try:
        domain = (
            website.replace("https://", "")
            .replace("http://", "")
            .replace("www.", "")
            .split("/")[0]
        )

        return f"contact@{domain}"

    except:
        cleaned_name = name.lower().replace(" ", "")
        return f"{cleaned_name}@gmail.com"


df["Generated_Email"] = df.apply(
    lambda row: generate_email(row["Name"], row["Website"]),
    axis=1
)

# -----------------------------
# Add Timestamp
# -----------------------------

generated_time = datetime.now().strftime("%d %B %Y %I:%M %p")

df["Generated_On"] = generated_time

# -----------------------------
# Create Output Folder
# -----------------------------

os.makedirs("output", exist_ok=True)

# -----------------------------
# Export to Excel
# -----------------------------

excel_output = "output/lead_generation_report.xlsx"

df.to_excel(excel_output, index=False)

# -----------------------------
# Export Cleaned CSV
# -----------------------------

csv_output = "output/cleaned_leads.csv"

df.to_csv(csv_output, index=False)

# -----------------------------
# Console Messages
# -----------------------------

print("=" * 50)
print("Lead Generation Automation Completed")
print("=" * 50)

print(f"\nTotal Leads Processed: {len(df)}")

print(f"\nExcel File Saved:")
print(excel_output)

print(f"\nCSV File Saved:")
print(csv_output)

print(f"\nReport Generated On:")
print(generated_time)

print("\nAutomation Finished Successfully!")