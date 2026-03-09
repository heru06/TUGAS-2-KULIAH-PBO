from Bank_Account import BankAccount, ATM

account1 = BankAccount("Heru", 1234, 1000000)

atm = ATM(account1)

if atm.login():
    atm.menu()