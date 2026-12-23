class BankAccount:
    def get_interest_rate(self):
        return 0.02  # Suku bunga default 2%

class SavingsAccount(BankAccount):
    def get_interest_rate(self):
        return 0.03  # Suku bunga tabungan 3%

class FixedDepositAccount(BankAccount):
    def get_interest_rate(self):
        return 0.05  # Suku bunga deposito 5%

# Fungsi untuk menghitung bunga
def calculate_interest(account, balance):
    interest_rate = account.get_interest_rate()
    interest = balance * interest_rate
    return interest

# Objek dari masing-masing akun bank
savings = SavingsAccount()
fixed_deposit = FixedDepositAccount()

# Menghitung bunga untuk saldo 10.000 di masing-masing akun
savings_interest = calculate_interest(savings, 10000)
fixed_deposit_interest = calculate_interest(fixed_deposit, 10000)

print(f"Bunga Tabungan: {savings_interest}")
print(f"Bunga Deposito: {fixed_deposit_interest}")
