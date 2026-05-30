# Number Guessing Game
# Ask the user to guess the number.
number = int(input("please guess number"))
while number != 7:
 
 if number > 7:
  print ("too high")
 elif  number < 7 :
  print ("too low")
 number = int(input("please guess number again"))
      
print ("Correct")
