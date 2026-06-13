a=int(input("enter a number: "))
b=len(str(a))#b is the number of digits in the number
c=str(a)
d=0
for i in range(0,b):
    i+=1
    d=d*10+int(c[b-i])
print(f"The reverse of this number is: {d}")

if a == d:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")
