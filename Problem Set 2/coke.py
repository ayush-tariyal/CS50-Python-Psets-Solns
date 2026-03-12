amount = 50

while amount > 0:
    print(f"Amount Due: {amount}")
    enter_coin = int(input("Insert coin: "))
    if enter_coin == 25 or enter_coin == 10 or enter_coin == 5:
        amount = amount - enter_coin
        
if amount == 0:
    print("Change owed: 0")
else:
    print(f'Change owed: {-amount}')