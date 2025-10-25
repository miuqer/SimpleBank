class Account:
    def __init__(self,acc_num,acc_name,acc_balance):
            self._account_number=acc_num
            self._account_name=acc_name
            self._account_balance=acc_balance
    @property
    def account_number(self):
          return self._account_number
    @property
    def account_balance(self):
          return self._account_balance
    @property
    def account_name(self):
          return self._account_name
    def show_info(self):
          print(f"name:{self._account_name}----Account Number : {self._account_number}----- your balance is : ${self._account_balance}")
    def deposit(self,amount):
        if amount>0:
              self._account_balance+=amount
              print(f"The deposit of ${amount} was successful.")
        else:
              print("Incorrect input value")
    def withdraw(self,amount):
        if amount>0 and amount<=self._account_balance:
                self._account_balance-=amount
                print(f"The withdrawal  of ${amount} was successful.")
        elif amount>self._account_balance:
            print("Lack of balance in the account")
        else: print("Incorrect input value")
class SavingsAccount(Account):
      def __init__(self, acc_num, acc_name, acc_balance,interest_rate):
            super().__init__(acc_num, acc_name, acc_balance,)
            self._interest_rate=interest_rate
      @property
      def interest_rate(self):
            return self._interest_rate
      def add_interest(self):
            self._account_balance+=self._account_balance*(self._interest_rate/100)
class CheckingAccount(Account):
      def __init__(self, acc_num, acc_name, acc_balance,acc_fee=2):
            super().__init__(acc_num, acc_name, acc_balance)
            self._account_fee=acc_fee
      @property
      def fee (self):
            return self._account_fee
      def withdraw(self, amount):
            if amount>0 and amount<=self._account_balance-self._account_fee:
                self._account_balance-=amount+self._account_fee
                print(f"The withdrawal  of ${amount} was successful.(fee : {self._account_fee})")
            elif amount+ self._account_fee>self._account_balance:
                  print("Lack of balance in the account")
            else: print("Incorrect input value")
            
            
class Bank:
      def __init__(self):
            self._account=[]
      @property 
      def accounts (self):
            return self._account
      def create_account (self, acc_num, acc_name, acc_balance,acc_type="regular",interest_rate=None,acc_fee=2):
            if acc_type=="savings":
                  if interest_rate==None:
                        print("Error: Savings accounts require an interest rate.")
                        return
                  else:
                        acc=SavingsAccount(acc_num, acc_name, acc_balance,interest_rate)
                        self._account.append(acc)
            elif acc_type=="CheckingAccount":
                  acc=CheckingAccount(acc_num, acc_name, acc_balance,acc_fee)
                  self._account.append(acc)
            else:
                  acc=Account(acc_num, acc_name, acc_balance)
                  self._account.append(acc)
            print("Account creation was successful.")
      def _find_account(self, acc_num):
            found_acc=None
            for acc in self._account:
                  if acc.account_number==acc_num:
                        found_acc=acc
            return found_acc
      def deposit_to_account(self,acc_num,amount):
            account=self._find_account(acc_num)
            if account==None:
                  print("Account not found")
            else: account.deposit(amount)
      def withdraw_to_account(self,acc_num,amount):
            account=self._find_account(acc_num)
            if account==None:
                  print("Account not found")
            else: account.withdraw(amount)
      def get_account_info(self, acc_num):
            account=self._find_account(acc_num)
            if account==None:
                  print("Account not found")
            else: account.show_info()
      def interest_to_account(self, acc_num):
            account=self._find_account(acc_num)
            if account==None:
                  print("Account not found")
            elif isinstance(account, SavingsAccount):
                  account.add_interest()
                  print("Interest added.")
            else:
                  print("Error: Interest can only be added to savings accounts.")

            
bank=Bank()
bank.create_account(1001, "Mehrdad", 500)
bank.create_account(1002, "Sara", 1000)
bank.create_account(1003, "thmin", 2000,"savings",10)
bank.create_account(1004, "mahbod", 2000,"savings")
bank.create_account(1005, "mahbod", 2000, acc_type="CheckingAccount", acc_fee=4)
bank.deposit_to_account(1001,200)
bank.withdraw_to_account(1002,500)
bank.get_account_info(1001)
bank.get_account_info(1002)
bank.get_account_info(1385)
bank.interest_to_account(1003)      
bank.get_account_info(1003)        
bank.interest_to_account(1001)
bank.withdraw_to_account(1004,496)
bank.get_account_info(1004)
print("\n--- Testing Checking Account ---")
bank.withdraw_to_account(1005, 100)
bank.get_account_info(1005)
bank.withdraw_to_account(1005, 1893)
bank.get_account_info(1005)