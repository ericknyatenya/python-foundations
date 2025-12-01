"""
Bank account class demonstrating OOP principles.
"""


class BankAccount:
    """A simple bank account class."""
    
    interest_rate = 0.02  # Class variable
    
    def __init__(self, account_holder, initial_balance=0):
        """
        Initialize a bank account.
        
        Args:
            account_holder (str): Name of the account holder.
            initial_balance (float): Initial account balance.
        """
        self.account_holder = account_holder
        self.balance = initial_balance
    
    def deposit(self, amount):
        """
        Deposit money into the account.
        
        Args:
            amount (float): Amount to deposit.
        
        Returns:
            float: New balance.
        """
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance:.2f}")
            return self.balance
        else:
            print("Deposit amount must be positive.")
            return self.balance
    
    def withdraw(self, amount):
        """
        Withdraw money from the account.
        
        Args:
            amount (float): Amount to withdraw.
        
        Returns:
            float: New balance if successful, None otherwise.
        """
        if amount > self.balance:
            print(f"Insufficient funds. Current balance: ${self.balance:.2f}")
            return None
        elif amount > 0:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance:.2f}")
            return self.balance
        else:
            print("Withdrawal amount must be positive.")
            return None
    
    def apply_interest(self):
        """Apply interest to the account."""
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest applied: ${interest:.2f}. New balance: ${self.balance:.2f}")
    
    def get_balance(self):
        """
        Get the current balance.
        
        Returns:
            float: Current balance.
        """
        return self.balance
    
    def display_info(self):
        """Display account information."""
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: ${self.balance:.2f}")


class SavingsAccount(BankAccount):
    """A savings account with withdrawal limits."""
    
    def __init__(self, account_holder, initial_balance=0, withdrawal_limit=3):
        """
        Initialize a savings account.
        
        Args:
            account_holder (str): Name of the account holder.
            initial_balance (float): Initial balance.
            withdrawal_limit (int): Maximum withdrawals per month.
        """
        super().__init__(account_holder, initial_balance)
        self.withdrawal_limit = withdrawal_limit
        self.withdrawals_made = 0
    
    def withdraw(self, amount):
        """
        Withdraw money with limit checking.
        
        Args:
            amount (float): Amount to withdraw.
        
        Returns:
            float: New balance if successful, None otherwise.
        """
        if self.withdrawals_made >= self.withdrawal_limit:
            print(f"Withdrawal limit of {self.withdrawal_limit} reached.")
            return None
        
        self.withdrawals_made += 1
        return super().withdraw(amount)
