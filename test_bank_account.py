import unittest
from unittest.mock import patch
from Bank_Account import BankAccount, ATM


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("Heru", 1234, 100000)

    def test_deposit(self):
        result = self.account.deposit(50000)
        self.assertTrue(result)
        self.assertEqual(self.account.get_balance(), 150000)

    def test_withdraw(self):
        result = self.account.withdraw(30000)
        self.assertTrue(result)
        self.assertEqual(self.account.get_balance(), 70000)

    def test_withdraw_saldo_tidak_cukup(self):
        result = self.account.withdraw(200000)
        self.assertFalse(result)

    def test_check_pin_benar(self):
        self.assertTrue(self.account.check_pin(1234))

    def test_check_pin_salah(self):
        self.assertFalse(self.account.check_pin(9999))


class TestATM(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("Heru", 1234, 100000)
        self.atm = ATM(self.account)

    @patch('builtins.input', side_effect=['1234'])
    def test_login_berhasil(self, mock_input):
        result = self.atm.login()
        self.assertTrue(result)

    @patch('builtins.input', side_effect=['1111', '2222', '3333'])
    def test_login_gagal(self, mock_input):
        result = self.atm.login()
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()