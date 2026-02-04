class Bank:
    # Constructor
    def __init__(self, username, password, balance):
        self.username = username
        self.__password = password
        self.__balance = balance

    def _auth(self, name, pwd):
        return name == self.username and pwd == self.__password

    # Deposit money
    def deposit(self, name, pwd, money):
        if not self._auth(name, pwd):
            print("Authentication failed")
            return

        if money <= 0:
            print("Invalid amount")
            return

        self.__balance += money
        print(f"Deposit completed: {money}")
        return f"{self.username} Balance = {self.__balance}"

    # Withdraw money
    def withdraw(self, name, pwd, money):
        if not self._auth(name, pwd):
            print("Authentication failed")
            return

        if money <= 0:
            print("Invalid amount")
            return

        if money > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= money
        print(f"Withdraw completed: {money}")
        return f"{self.username} Balance = {self.__balance}"

    # Transfer money
    def transfer(self, name, pwd, money, receiver):
        if not self._auth(name, pwd):
            print("Authentication failed")
            return

        if money <= 0:
            print("Invalid amount")
            return

        if money > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= money
        receiver.__balance += money
        print(f"Transferred {money} to {receiver.username}")
        return f"{self.username} Balance = {self.__balance}"

    # Pay service
    def pay_service(self, name, pwd, money, service_name):
        if not self._auth(name, pwd):
            print("Authentication failed")
            return

        if money <= 0:
            print("Invalid amount")
            return

        if money > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= money
        print(f"{service_name} payment successful: {money}")
        return f"{self.username} Balance = {self.__balance}"

    def show_balance(self):
        return f"{self.username} Balance = {self.__balance}"

    # Destructor
    def __del__(self):
        print("Leaving bank system...")


user = Bank("lavann", "123", 10000)
user2 = Bank("Chaeunwoo", "321", 5000)

print(user.show_balance())
print(user.deposit("lavann", "123", 4000))
print(user.withdraw("lavann", "123", 1500))
print(user.transfer("lavann", "123", 3000, user2))
print(user2.show_balance())
print(user.pay_service("lavann", "123", 2000, "Internet"))