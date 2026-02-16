class Mpesa:
    def __init__(self,phone_number,amount):
        self.phone_number=phone_number
        self.amount=amount
    def transaction_info(self):
        return f" phone_number: {self.phone_number}: {self.amount}"
#child class
class SendMoney(Mpesa):
    def send(self):
        return f"sending Kes {self.amount} to {self.phone_number}"
class WithdrawMoney(Mpesa):
     def withdraw(self):
        return f"Withdrawing Kes {self.amount} to {self.phone_number}"
# create object
t1=SendMoney("0113832922",2600)
print(t1.send())
t2=WithdrawMoney("0721931162",2600)
print(t2.withdraw)
