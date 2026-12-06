import pandas as pd

# Load ticket data
df = pd.read_csv("ticket_data.csv")

# Display ticket details
print("IT Service Ticket Quality Analysis")
print("----------------------------------")

print("\nTotal Tickets:", len(df))

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check ticket status
print("\nTicket Status Summary:")
print(df["Status"].value_counts())

# Check priority
print("\nPriority Summary:")
print(df["Priority"].value_counts())

# Identify tickets with missing assignment
missing_assigned = df[df["Assigned_To"].isnull()]

print("\nTickets Without Assignment:")
print(missing_assigned[["Ticket_ID", "Category", "Priority"]])

# Calculate average resolution time
resolved = df[df["Status"] == "Resolved"]

if not resolved.empty:
    print(
        "\nAverage Resolution Time:",
        resolved["Resolution_Hours"].mean(),
        "hours"
    )

# Save quality report
df["Quality_Issue"] = df["Assigned_To"].isnull()

df.to_csv("ticket_quality_report.csv", index=False)

print("\nQuality report generated successfully!")
