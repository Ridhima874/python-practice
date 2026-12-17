# Take a string as input and print its length without using len().
# a="hello world"
# count=0
# for i in a:
#     count=count+1
# print(count) 


# 2. Take a string and print each character on a separate line.
# a="hello world"
# for i in a:
#     print(i)

# 3. Count the number of vowels in a string.
# a="hello beautiful world"
# count=0
# for i in a:
#     if(i in "aeiouAEIOU"):
#         count+=1
# print(count)       
#or
# a ="I love python,it's easy and powerful"
# vowel = ["a","e","i","o","u","A","E","I","O","U"]
# count = 0
# for i in a:
#     if i in vowel:
#         count = count + 1

# print("Total vowels:",count)

# Count uppercase and lowercase letters separately.
# a="HeLLo WoRld"
# u_count=0
# l_count=0
# for i in a:
#     if(i>="A" and i<="Z" ):
#         u_count+=1
#     elif(i>="a" and i<="z"):
#         l_count+=1

# print(u_count,l_count)

# Count digits, alphabets and special characters in a string.
# a = "Hello Python 123 @# World 456!"
# alpha=0
# digit=0
# special=0
# for i in a:
#     if((i>="a" and i<="z") or (i>="A" and i<="Z")):   #- "H" is between A and Z → True
#        alpha+=1                                                #- "H" is between a and z → False
#                                                       # We use or because either one condition can be true.
                                                        #and-only if both true:or-even when only one is true
#     elif(i>="0" and i<="9"):    #When the loop runs, i gets "H", "e", "l", "1", "2", "3" etc.
#          digit+=1               # So we compare digits as characters: "0" to "9".
#     elif(i!=" "):               # If you want to compare them as actual numbers, you would first
#          special+=1             # need to convert them using int(i)
# print(alpha)                 
# print(digit)  
# print(special)        


# Reverse a string without using slicing ([::-1]).
# a="Hello World"
# # print(a[::-1])  #slicing
# for i in range(len(a)-1,-1,-1):
#     print(a[i],end=" ")


# Check whether a string is a palindrome.
a="level"
b=str()
for i in a:
    if(len(a)-1==a[0]):
        print()