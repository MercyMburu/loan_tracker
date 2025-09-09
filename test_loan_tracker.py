# test_loan_tracker.py
import unittest
import os
import csv
import loan_tracker

class TestLoanTracker(unittest.TestCase):
    def setUp(self):
        # Use a test file so we don't touch the real loans.csv
        self.test_file = "test_loans.csv"
        loan_tracker.FILE_NAME = self.test_file
        # Ensure a fresh file
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        loan_tracker.initialize_file()

    def tearDown(self):
        # Remove test file when done
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_loan_record(self):
        loan_tracker.add_loan_record("L001", "John Doe", "0712345678", 5000, "2025-09-10")
        with open(self.test_file, "r", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["Client"], "John Doe")
        self.assertEqual(rows[0]["LoanID"], "L001")

    def test_record_repayment_by_loanid(self):
        loan_tracker.add_loan_record("L002", "Jane Doe", "0722334455", 3000, "2025-09-15")
        updated = loan_tracker.record_repayment_by_loanid("L002")
        self.assertTrue(updated)
        with open(self.test_file, "r", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]["Repaid"], "1")

if __name__ == "__main__":
    unittest.main()
