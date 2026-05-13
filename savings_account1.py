from Account import Account

class SavingsAccount(Account):
    def __init__(self, name, balance, interest_rate = 0.02, withdrawal_limit = 100):
        super().__init__(name, balance)
        self.interest_rate = interest_rate
        self.withdrawal_limit  = withdrawal_limit

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Applied interest: {interest}. New balance: {self.get_balance()}")

    def withdrawal(self, amount):

         if amount > self.withdrawal_limit:
            print(f"Withdrawal limit is ${self.withdrawal_limit}.")
         else:
            print("Withdrawal is within limit.")
            super().withdraw(amount)
            print(f"withdrawal")


# Example usage
savings = SavingsAccount("Faith", 1000, 0.02)
print(f"initial balance: ${savings.get_balance()}")
savings.deposit(500)
savings.withdrawal(1000)
savings.apply_interest()