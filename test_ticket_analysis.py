import unittest
import pandas as pd
from ticket_analysis import audit_tickets


class TestTicketAnalysis(unittest.TestCase):

    def test_missing_assignment(self):
        df = pd.DataFrame({
            "Ticket_ID": [1],
            "Assigned_To": [None],
            "Status": ["Open"],
            "Priority": ["High"],
            "Resolution_Hours": [2]
        })

        result = audit_tickets(df)
        self.assertTrue(result.loc[0, "Quality_Issue"])

    def test_invalid_status(self):
        df = pd.DataFrame({
            "Ticket_ID": [1],
            "Assigned_To": ["John"],
            "Status": ["Pending"],
            "Priority": ["High"],
            "Resolution_Hours": [2]
        })

        result = audit_tickets(df)
        self.assertTrue(result.loc[0, "Quality_Issue"])

    def test_valid_ticket(self):
        df = pd.DataFrame({
            "Ticket_ID": [1],
            "Assigned_To": ["John"],
            "Status": ["Open"],
            "Priority": ["High"],
            "Resolution_Hours": [2]
        })

        result = audit_tickets(df)
        self.assertFalse(result.loc[0, "Quality_Issue"])


if __name__ == "__main__":
    unittest.main()
