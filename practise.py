# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = a + b
# print("The sum is:", c)



# m1= input("Enter first movie: ")
# m2= input("Enter second movie: ")
# m3= input("Enter third movie: ")

# movies = [m1, m2, m3]
# print("Here are your movies:", movies)



# list1 = [1,2,2,1]
# list2 = list1.copy()
# list2.reverse()

# if (list1 == list2):
#     print("Both are same")
# else:
#     print("Both are different")


# i=1
# while i<=10:
#     print("2 *", i, "=", 2*i)
#     i+=1

    
# nums = [1,4,9,16,25,36,49,64,81,100]

# for i in nums:
#     print(i)
   

# tup = (1,4,9,16,25,36,49,64,81,100)

# num = int(input("Enter a number to search: "))
# i=0
# while i<len(tup):
#     if tup[i] == num:
#         print("Number found at index", i)
#         break
#     i+=1
# else:
#     print("Number not found")
    
    
# num = int(input("Enter a number to search: "))
# fact=1
# for i in range(1,num+1):
#     fact*=i
# print("The factorial is:", fact)
    

# def calc_len(my_list):
#     return len(my_list)

# def prt_elements(my_list):
#     for element in my_list:
#         print(element,end=" ")  # to print all elements in a single line

# list = [1,2,3,4,5,6,7,8,10]
list = ["apple", "banana", "cherry", "date", "elderberry"]
# length = calc_len(list)
# print("The length of the list is:", length)
# prt_elements(list)


# def calc_factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact




# num = int(input("Enter a number: "))
# val=calc_factorial(num)
# print("The factorial is:", val)


# def calc_to_inr(dollar):
#     inr = dollar * 82.74
#     return inr


# dollar = float(input("Enter amount in dollars: "))
# rupee= calc_to_inr(dollar)
# print("The amount in INR is:", rupee)

# recursion

# def  show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
#     print("end")
    
# show(5)   


# def factorial(n):
#     if (n==0 or n==1):
#         return 1
#     else:
#         return n * factorial(n-1)
# print("end")


# print (factorial(5))   


# def cal_sum(n):
#     if n==0:
#         return 0
#     else:
#         return n + cal_sum(n-1)
    
    
# num = int(input("Enter a number: "))
# result = cal_sum(num)
# print("The sum is:", result)



# def prt_numbers(list, indx):
#     if indx==len(list):
#         return
#     print(list[indx])
#     prt_numbers(list, indx+1)

# list=[5,3,8,6,2]  
# indx=0
# prt_numbers(list,indx)