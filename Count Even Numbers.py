#Write a program that prints all even numbers from 1 to 30.
# At the end, print how many even numbers were found.
counter = 0 
for num in range (1,31): 
    if num % 2 == 0 :
        print(num ) 
        counter += 1
        print("Total even numbers found:", counter) 