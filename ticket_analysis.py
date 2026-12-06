import pandas as pd

# Load ticket dataset
df = pd.read_csv("ticket_data.csv")

print("FINAL QUALITY AUDIT REPORT")
print("---------------------------")

# Total tickets
print("Total Tickets:", len(df))

# Missing assignments
missing_assignments = df["Assigned_To"].isnull().sum()
print("Missing Assignments:", missing_assignments)

# Duplicate ticket IDs
duplicates = df["Ticket_ID"].duplicated().sum()
print("Duplicate Tickets:", duplicates)

# Invalid status
valid_status = ["Open", "Resolved", "Closed"]
invalid_status = (~df["Status"].isin(valid_status)).sum()
print("Invalid Status:", invalid_status)

# Invalid priority
valid_priority = ["High", "Medium", "Low"]
invalid_priority = (~df["Priority"].isin(valid_priority)).sum()
print("Invalid Priority:", invalid_priority)

# Negative resolution hours
negative_hours = (df["Resolution_Hours"] < 0).sum()
print("Negative Resolution Hours:", negative_hours)

# Identify quality issues
df["Quality_Issue"] = df["Assigned_To"].isnull()

df.to_csv("ticket_quality_report.csv", index=False)

print("\nAudit Summary:")
if missing_assignments > 0:
    print("Action Required: Assign owners to unassigned tickets.")
else:
    print("All tickets have assigned owners.")

print("\nAudit Completed Successfully!")
