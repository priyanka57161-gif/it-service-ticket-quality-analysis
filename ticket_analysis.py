import pandas as pd

# Load ticket dataset
df = pd.read_csv("ticket_data.csv")

print("FINAL QUALITY AUDIT REPORT")
print("---------------------------")

# Total tickets
total_tickets = len(df)
print("Total Tickets:", total_tickets)

# Missing assignments
missing_assignments = df["Assigned_To"].isnull()
print("Missing Assignments:", missing_assignments.sum())

# Duplicate ticket IDs
duplicate_ids = df["Ticket_ID"].duplicated(keep=False)
print("Duplicate Tickets:", df["Ticket_ID"].duplicated().sum())

# Invalid status
valid_status = ["Open", "Resolved", "Closed"]
invalid_status = ~df["Status"].isin(valid_status)
print("Invalid Status:", invalid_status.sum())

# Invalid priority
valid_priority = ["High", "Medium", "Low"]
invalid_priority = ~df["Priority"].isin(valid_priority)
print("Invalid Priority:", invalid_priority.sum())

# Negative resolution hours
negative_hours = df["Resolution_Hours"] < 0
print("Negative Resolution Hours:", negative_hours.sum())

# Identify all quality issues
df["Quality_Issue"] = (
    missing_assignments |
    duplicate_ids |
    invalid_status |
    invalid_priority |
    negative_hours
)

# Add issue details
df["Issue_Details"] = ""

df.loc[missing_assignments, "Issue_Details"] += "Missing Assignment; "
df.loc[duplicate_ids, "Issue_Details"] += "Duplicate Ticket ID; "
df.loc[invalid_status, "Issue_Details"] += "Invalid Status; "
df.loc[invalid_priority, "Issue_Details"] += "Invalid Priority; "
df.loc[negative_hours, "Issue_Details"] += "Negative Resolution Hours; "

# Generate quality report
df.to_csv("ticket_quality_report.csv", index=False)

# Audit summary
print("\nAudit Summary:")

if df["Quality_Issue"].any():
    print("Action Required: Quality issues found.")
    print("Tickets Requiring Attention:", df["Quality_Issue"].sum())
else:
    print("All tickets passed the quality audit.")

print("\nAudit Completed Successfully!")
