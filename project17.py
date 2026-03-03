bill = int(input("How much was the bill?"))
pay = int(input("How much did  you pay?"))

if pay == bill:
    print("You do not owe any money")

if pay < bill:
    print("You owe", bill - pay)

if pay > bill:
    print("You should recieve", pay - bill)