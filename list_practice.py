# l1=[2,3,4]
# sum=0
# for i i range()

# a= [5, 10, 15, 20]
# print(sum(a))


# nums = [12, 45, 7, 89, 23]
# min=nums[0]
# for i in range(0,len(nums),1):
#     if(nums[i]<min):
#         min=nums[i]
# print(min)


# nums = [10, -5, 0, 8, -2, 0, 7]
# p_count=0
# n_count=0
# z_count=0
# for i in range(0,len(nums),1):
#     if(nums[i]>0):
#         p_count+=1
#     elif(nums[i]<0):
#         n_count+=1
#     else:
#         z_count+=1   
# print("Positive count:",p_count,",Negative count:",n_count,",Zero count:",z_count)             

# 9)Ek new list banao jismein original list ke har element ka square ho:
# nums = [2, 3, 4, 5]
# sq_nums=[]
# for i in range(0,len(nums)):
#     sq_nums=nums[i]*nums[i]
#     print(sq_nums)



# 10)reverse the given list:(range se kiya)
# num = [10, 20, 30, 40, 50]
# reverse_num=[]
# for i in range(len(num)-1,-1,-1):
#     reverse_num.append(num[i])
# print(reverse_num)
 
    
#10)(done with slicing)
#  nums = [10, 20, 30, 40, 50]
# reverse_num=[]
# for i in nums[::-1]:
#      reverse_num.append(i)
# print(reverse_num)

# a = [10, -5, 20, -8, 15, -2]
# sum=0
# for i in range(0,len(a),1):
#     if(a[i]>0):
#         sum=sum+a[i]
# print(sum)


# a = [5, 12, 8, 20, 15, 3, 25]
# count=0
# for i in range(0,len(a),1):
#     if(a[i]>10):
#         count+=1
# print(count)        
    


# a = [2, 4, 6, 8, 10]
# new=[]
# for i in range(0,len(a),1):
#     new.append(a[i]*5)
# print(new)   
 
#List mein kisi particular number ki frequency count karo.
# a = [2, 5, 2, 8, 2, 9, 5]
# target = 2
# count=0
# for i in range(0,len(a)):
#     if(a[i]==2):
#         count+=1
        
# List mein even aur odd numbers separately count karo.
# a = [10, 15, 20, 25, 30, 35, 40]
# even_count=0
# odd_count=0
# for i in range(0,len(a),1):
#     if(a[i]%2==0):
#         even_count+=1
#     else:
#         odd_count+=1 
# print("Even count:",even_count,"Odd count:",odd_count)       

# # List ke saare positive numbers ka sum nikalo.
# a = [10, -5, 20, -8, 15, -2]
# p_sum=0
# for i in range(0,len(a)):
#     if(a[i]>0):
#         p_sum=p_sum+a[i]
# print("Positive sum:",p_sum)        


# List ke har element ko 5 se multiply karke new list banao.
# a = [2, 4, 6, 8, 10]
# b=[]
# for i in range(0,len(a)):
#     b.append(a[i]*5)
# print(b)    


# List ke saare negative numbers ko 0 se replace karo.
# a = [10, -5, 20, -8, 15, -2]
# for i in range(0,len(a)):
#     if(a[i]<0):
#         a[i]=0
# print(a) 
# 
# List mein second smallest number find karo.
# a = [45, 12, 67, 3, 29]
# smallest=a[0]
# for i in a:
#     if(i<smallest):
#       smallest=i
# a.remove(smallest)      
# second=a[0]
# for i in a:
#    if(i<second):
#       second=i
# print(second)   

# List ke saare elements ko reverse karke new list banao. reverse() use nahi karna.
# a = [10, 50, 30, 40, 20]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)    
    
# List ke alternate elements print karo.
# a = [10, 20, 30, 40, 50, 60]
# for i in range(0,len(a),2):
#     print(a[i])
# # or
# a = [10, 20, 30, 40, 50, 60]   
# print(a[::2])  #slicing
   
# List mein kitne numbers 3 aur 7 dono se divisible hain?
# a = [21, 14, 42, 18, 35, 63, 12]
# count=0
# for i in a:
#     if(i%3==0 and i%7==0):
#         count+=1
# print(count)        


# List se duplicate elements remove karke new list banao.
# a = [1, 2, 3, 2, 4, 1, 5]
# b=[]
# for i in a:
#     if(i not in b):
#         b.append(i)
# print(b)    
     

# Saare zeros ko end mein shift karo.
# a = [0, 5, 0, 3, 8, 0, 2]
# b=[]
# for i in a:
#     if i==0 :
#         b.append(i)     
#         a.remove(i)             #List se elements remove karte waqt for i in a avoid karna, kyunki list ke indexes shift hote rehte hain.
# a.extend(b)
# print(a)
# or(better)
# a = [0, 5, 0, 3, 8, 0, 2]
# b = []

# i = 0

# while i < len(a):
#     if a[i] == 0:
#         b.append(a.pop(i)) #Sabse important line:
#                            # b.append(a.pop(i))
#                            # Aur uske baad i += 1 nahi kiya.
#                            # Kyun?
#                            # Kyunki jab current index se element remove hota hai, toh next element automatically usi index par aa jata hai.
#                            # Isliye humein same index dobara check karna hota hai.
#     else:
#         i += 1
# a.extend(b)
# print(a)
# #or(easy)
# a = [0, 5, 0, 3, 8, 0, 2]
# b = []
# for i in a:
#     if i != 0:
#         b.append(i)
# for i in a:
#     if i == 0:
#         b.append(i)
# print(b)

       
# Do lists ko combine karke third list banao.            
# a = [1, 2, 3]
# b = [4, 5, 6]
# c=[]
# for i in a:
#     c.append(i)
# for i in b:
#     c.append(i)    
# print(c)    
# 
#   
# Do lists ke common elements find karo.
# a = [1, 2, 3, 4, 5,5]
# b = [3, 4, 5,5, 6, 7]
# c=[]
# for i in a:
#     if(i in b and i not in c) :
#         c.append(i)
# print(c)        

# List palindrome hai ya nahi check karo.
# a = [1, 2, 3, 2, 1]
# b=[]
# for  i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# if(b==a):
#     print("Palindrome",b)
# else:
#     print("Not Palindrome",b)    


# List se saare zeros remove karke new list banao.
# nums = [0, 5, 0, 3, 8, 0, 2]


# List ke elements ko left side shift karo (first element last mein).
# nums = [10, 20, 30, 40, 50]

# List mein largest aur smallest number ke index find karo.
# a = [10, 50, 20, 5, 80, 30]

# List ke elements ko left rotate karo ek position.
# a = [10, 20, 30, 40, 50]
# Expected output:[20, 30, 40, 50, 10]

# List mein consecutive duplicate elements count karo.
# a = [1, 1, 2, 3, 3, 3, 4, 5, 5]

# List ko ascending order mein sort karo without sort().
# a = [5, 2, 8, 1, 9, 3]



# Q20. List mein missing number find karo (numbers 1 se 6 tak hone chahiye).
# a = [1, 2, 4, 5, 6]