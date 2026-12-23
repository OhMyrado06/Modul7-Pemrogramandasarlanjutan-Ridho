class BankAccount:
    def get_interest_rate(self):
        return 0.02  # Suku bunga default 2%

class SavingsAccount(BankAccount):
    def get_interest_rate(self):
        return 0.03  # Suku bunga untuk tabungan 3%

class FixedDepositAccount(BankAccount):
    def get_interest_rate(self):
        return 0.05  # Suku bunga untuk deposito 5%

# Objek dari masing-masing jenis akun
savings = SavingsAccount()
fixed_deposit = FixedDepositAccount()

print("Bunga Tabungan:", savings.get_interest_rate())
print("Bunga Deposito:", fixed_deposit.get_interest_rate())
