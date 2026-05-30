
correct_password = "python123"
attemp = 0 
#pass_word = input ("please enter the password")
while attemp < 3: 
 pass_word = input ("please enter the password")
 if pass_word == correct_password:
  print ("Access granted")
  break
 else:
  print ("incorrect Password , plears try again")
  attemp +=1 
  if attemp == 3:
   print ("Account Locked")
    