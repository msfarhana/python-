# def greet():
#     print("good morning")
#     print("have a nice day")
# greet()

# def square():
#     a=int(input("enter the number"))
#     print(a*a)
# square()
# def cube():
#     a=int(input("enter the number"))
#     print(a*a*a)
# cube()
# def even():
#     a=int(input("enter the number"))
#     print(a%2==0)
# even()

# def largest():
#     a=int(input("enter first number:"))
#     b=int(input("enter second numbers:"))
#     if a>b:
#         print("largest =",a)
#     else:
#         print("Largest =",b)
# largest()    

# def smallest():
#     a=int(input("enter first number:"))
#     b=int(input("enter second numbers:"))
#     c=int(input("enter third numbers"))
#     if a<b and a<c:
#         print("smallest =",a)
#     elif b<c:
#         print("smallest =",b)
#     else:
#         print("smallest",c)
# smallest()    

# def table():
#     n= int(input("Enter a number:"))
#     for i in range(1,11):
#         print(n,"x",i,"=",n*i)
# table()

# def sum_numbers():
#     a=int(input("Enter first numbers:"))
#     b=int(input("Enter second numbers:"))
#     print("sum=",a+b)
# sum_numbers()

# def factorial():
#     n=int(input("Enter a number:"))
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print("Factorial =",fact)
# factorial()
       
# def reverse_number():
#     n=int(input("Enter a number:"))
#     rev=0
#     while n>0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     print("Reverse=",rev)
# reverse_number()

# def palindromenumber():
#     n=int(input("Enter a number:"))
#     temp=n
#     rev=0
#     while n>0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     if temp==rev:
#         print("palindrome")
#     else:
#         print("not palindrome")

# palindromenumber()

# def count_digits():
#     n=int(input("Enter a number:"))
#     count=0
#     while n>0:
#         count=count+1
#         n=n//10
#     print("Number of digits =",count)
# count_digits()

# def sum_digits():
#     n=int(input("Enter a number:"))
#     total=0
#     while n>0:
#         digt=n%10
#         total=total+digt
#         n=n//10
#     print("Sum of digits =",total)
# sum_digits()

# def prime():
#     n=int(input("Enter a number: "))
#     count=0
#     for i in range(1,n+1):
#         if n % i==0:
#             count=count+1
#         if count==2:
#             print("Prime")
#         else:
#             print("Not prime")
# prime()

# def natural_numbers():
#     n=int(input("Enter n:"))
#     for i in range(1,n+1):
#         print(i)
# natural_numbers()

# def armstrong():
#     n=int(input("Enter a number:"))
#     temp=n
#     total=0
#     digits=len(str(n))
#     while n>0:
#         digit=n%10
#         total=total+digit**digits
#         n=n//10
#     if temp==total:
#         print("Amstrong number")
#     else:
#         print("Not Armstrong number")
# armstrong()

# def count_vowels():
#     s=input("Enter a string: ")
#     count=0
#     for ch in s:
#         if ch in "aeiouAEIOU":
#             count=count+1
#     print("Number of vowels=",count)
# count_vowels()

# def reverse_string():
#     s=input("Enter a string:")
#     print("Reverse=",s[::-1])
# reverse_string()

# def palindrome_string():
#     s=input("Enter a string:")
#     if s==s[::-1]:
#        print("palindrome")
#     else:
#         print("not palindrome")
# palindrome_string()


# def calculator():
#     a=float(input("Enter first number:"))
#     b=float(input("Enter second number:"))
#     op=input("Enter operator(+,-,*,/):")
#     if op=="+":
#         print("Result =",a+b)
#     elif op=="-":
#          print("Result =",a-b)
#     elif op=="*":
#         print("Result =",a*b)
#     elif op=="/":
#         print("Result =",a/b)
#     else:
#         print("Inval operator")
# calculator()
