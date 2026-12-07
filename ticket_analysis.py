import pandas as pd


def audit_tickets(df):
    df = df.copy()

    missing_assignments = df["Assigned_To"].isnull()
    duplicate_ids = df["Ticket_ID"].duplicated(keep=False)

    valid_status = ["Open", "Resolved", "Closed"]
    invalid_status = ~df["Status"].isin(valid_status)

    valid_priority = ["High", "Medium", "Low"]
    invalid_priority = ~df["Priority"].isin(valid_priority)

    negative_hours = df["Resolution_Hours"] < 0

    df["Quality_Issue"] = (
        missing_assignments |
        duplicate_ids |
        invalid_status |
        invalid_priority |
        negative_hours
    )

    df["Issue_Details"] = ""

    checks = {
        "Missing Assignment": missing_assignments,
        "Duplicate Ticket ID": duplicate_ids,
        "Invalid Status": invalid_status,
        "Invalid Priority": invalid_priority,
        "Negative Resolution Hours": negative_hours
    }

    for issue, condition in checks.items():
        df.loc[condition, "Issue_Details"] += issue + "; "

    return df


def main():
    df = pd.read_csv("ticket_data.csv")

    report = audit_tickets(df)

    print("FINAL QUALITY AUDIT REPORT")
    print("---------------------------")
    print("Total Tickets:", len(report))
    print("Missing Assignments:", report["Assigned_To"].isnull().sum())
    print("Duplicate Tickets:", report["Ticket_ID"].duplicated().sum())
    print("Tickets Requiring Attention:", report["Quality_Issue"].sum())

    report.to_csv("ticket_quality_report.csv", index=False)

    print("\nAudit Completed Successfully!")


if __name__ == "__main__":
    main()
