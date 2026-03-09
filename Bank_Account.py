class BankAccount:

    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.__pin = pin
        self.balance = balance

    def check_pin(self, pin):
        return self.__pin == pin

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.balance
        
class ATM:

    def __init__(self, account):
        self.account = account
        self.attempts = 0

    def login(self):
        while self.attempts < 3:
            pin = int(input("Masukkan PIN: "))
            if self.account.check_pin(pin):
                print("Login berhasil\n")
                return True
            else:
                self.attempts += 1
                print("PIN salah")

        print("Kartu anda diblokir")
        return False

    def menu(self):
        while True:

            print("\n=== MENU ATM ===")
            print("1. Cek Saldo")
            print("2. Tarik Tunai")
            print("3. Setor Tunai")
            print("4. Keluar")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                print("Saldo:", self.account.get_balance())

            elif pilihan == "2":
                jumlah = int(input("Jumlah tarik: "))
                if self.account.withdraw(jumlah):
                    print("Penarikan berhasil")
                else:
                    print("Saldo tidak cukup")

            elif pilihan == "3":
                jumlah = int(input("Jumlah setor: "))
                self.account.deposit(jumlah)
                print("Setor berhasil")

            elif pilihan == "4":
                print("Terima kasih")
                break