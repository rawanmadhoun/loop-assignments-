#Create a simple ATM program.
balance = 1000
Check_balance = 1
Deposit_money = 2
Withdraw_money = 3 
Exit = 4 
# ● If the user chooses 1, print the current balance.
while True: 
 service = int(input(" please enter the number of service you want"))
 if service == 1:
  print ("Current Balance is ", balance)
 elif service == 2:
  amount= int(input("enter the amount to deposit"))
  balance = balance + amount
  print ("balance after deposition",balance)
 elif service == 3:
   withdraw_amount = int(input("enter the amount to withdraw"))
   if  withdraw_amount > balance:
     print ("Insufficient balance")
   else: 
    balance = balance - withdraw_amount
    print ("balance after withdrawl",balance) 
 elif service ==4:
   print("Thank you")
   break
   
  