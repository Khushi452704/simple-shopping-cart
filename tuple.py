#Shopping Cart Program

foods=[]
prices=[]
total=0
while True:
    food=input("Enter your food to buy (q/Qto quite) ! :")
    if food.lower()=="q":
        break
    else:
        price=float(input(f"Enter the price of a {food}: Rs."))
        foods.append(food)
        prices.append(price)
        print()
print("-----YOUR CART-----")
for f in foods:
    print(f,end=" ")
for p in  prices:
    total+=p
    print()   
print(f"Your total is:{total}")