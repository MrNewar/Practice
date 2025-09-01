#handle exception for code below

# try:
#     with open("randim.tsftgsfts","r") as x:
#         lines = x.readlines()
# except FileNotFoundError:
#     print("smtg went wrong file not found")

#exception handle for code below

# shopping_cart = []
# for i in range(1,5):
#     item = input(f"{i}.input item : ")
#     shopping_cart.append(item)

# try:
#     index = int(input("enter the index of shopping cart item: "))
#     print(f"the item is {shopping_cart[index]}")

# except ValueError:
#     print("smtg went wrong try again")
# except IndexError:
#     print("smtg went wrong")



#Write a custom handler that raises InsufficientFundError for bank

class InsufficientFundError(Exception):
    def __init__(self,balance):
        self.balance = balance
        super().__init__(f"Insufficientbalance.you have {self.balance} balance. You must have at least 1000 balance")

funds = int(input("enter your money: "))

try:
    if funds < 1000:
        raise InsufficientFundError(funds)
except InsufficientFundError as e:
    print(e)