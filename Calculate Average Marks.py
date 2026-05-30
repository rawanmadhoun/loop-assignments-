#Ask the user how many marks they want to enter.
#Then ask them to enter the marks one by one.
#Finally, print the average mark.
marks = int(input("how many marks you want to inter?"))
total_sum =0 
for i in range (marks): 
   mark = int(input("please enter the  mark "))
   total_sum += mark 
average= total_sum/ marks
print ("average is", average)





    
  