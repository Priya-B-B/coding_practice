import re
import string
from logging import exception

import pytest
import requests

# a=123455
# sum=0
#
# for i in str(a):
#         sum=sum+int(i)
# print(sum)
#*****************************************************
#
# a=[10,20,100,40,50]
#
# max=a[0]
#
# for i in range(len(a)):
#     if a[i]>max:
#         max=a[i]
# print(max)
#**************************************************************
# a=[4,2,5,7]
#
# min=a[0]
#
# for i in range(len(a)):
#     if a[i]< min:
#         min=a[i]
#
# print(min)
#****************************************
#
# a="yuuiiiii"
# res={ }
#
# for i in a:
#     res[i]=res.get(i,0)+1
#
# for key,value in res.items():
#     print(key,":",value)

#*******************************************

# sen="hi ok hi hello"
# res={}
#
# sen_spl=sen.split()
#
# for a in sen_spl:
#     res[a]=res.get(a,0)+1
#
# for key,value in res.items():
#     print(key,value)

#*******************************************************
# sen="hi ok hi hello"
# res={}
#
# sen_spl=sen.split()
#
# for a in sen_spl:
#     if a in res:
#         res[a]=res[a]+1
#     else:
#         res[a]=1
# for key,value in res.items():
#     print(key,value)
#********************************************************8888
#
# n=[10,4,5,10,5]
#
# dup=[]
# m=[]
#
# for i in n:
#     if i not in dup:
#         dup.append(i)
#     else:
#         m.append(i)
#
# print(dup)
# print(m)
#
#**************************************
#
# n=5
# fact=1
#
# for i in range(1,n+1):
#     fact=fact*i
# print(f"{fact} * {i} = {fact}")
#**********************************************
# a=[10,40,50,20,10,60]
#
#
# second=list(set(a))
# second.sort()
# print(second[-2])
#sorted=sec_sort[-2]
#************************************************

# s="Hello worldA EARTH"
# vowels="aeiouAEIOU"
#
# vow_count=0
# const_count=0
#
# for i in s:
#     if i in vowels:
#         vow_count=vow_count+1
#     else:
#         const_count=const_count+1
# print(vow_count)
# print(const_count)
#***********************************************
# dict1={"a":10,"b":20}
# dict2={"name":"priya","age":30}
#
# dict1.update(dict2)
# print(dict1)
#******************************************

# a=[10,20,30,40,50,60]
# b=[50,60,10,20]
#
# common=[]
#
#
# for i in a:
#     if i in b:
#         common.append(i)
# print(common)
#*******************************************88
# dict={"a":10,"b":20,"c":10}
#
# data=sorted(dict.items(),key=get_value)
# print(data)
#****************************************
# def fact(num):
#     if num==0 or num==1:
#         return 1
#     else:
#         return num*fact(num-1)
#
# print(fact(0))
#*****************************************


# lst=[("a",1),("b",2)]
#
# d=dict(lst)
# print(d)
#***************************************

#
# s="a1b2n3"
# total=0
#
# for i in s:
#     if i.isdigit():
#         total=total+int(i)
# print(total)
#*****************************************

# s="Hello! ho are you doing??"
# punc=""
#
# for i in s:
#     if i not in string.punctuation:
#         punc=punc+i
# print(punc)
#*****************************************************
# sentence = "Python is a powerful programming language tert ertet"
# sen_split=sentence.split()
# # longest=sen_split[0]
#
# for sen in sen_split:
#     if len(sen) > len(longest):
#         longest=sen
#print(longest)
#*************************************************************


# sentence = "Python is a powerful programming language tert ertet"
# sen_split=sentence.split()
#
# print(len(sen_split))
#*****************************************************************8

# lst=[1,0,2,0,3,4,0]
# num=[]
# zero=[]
#
# for i in lst:
#     if i==0:
#         zero.append(i)
#     else:
#         num.append(i)
#
# num.extend(zero)
# print(num)
#****************************************************************

# lst=[[1,2],[2,3],[3,4]]
# l=[]
#
# for sub in lst:
#     for i in sub:
#         l.append(i)
# print(l)
#***************************************************************
# str = """The sun rises in the east. The sun sets in the west. The sun is bright. The
# sun gives us warmth and light. Without the sun, there would be no life on earth. The sun
# is the star at the center of our solar system sun."""
#
# str_split=str.split()
# count=0
# for i in str_split:
#     if i=="sun":
#         count=count+1
# print(count)
#*******************************
# def func(*args):
#     for i in args:
#         print((i))
#
# func(3,5,7,8,9,2,3,1,9,0)
#********************************************
# def func(**kwargs):
#     for i,j in kwargs.items():
#         print(i,j)
#
# func(name="priya",age=30)
#************************************************

# s="hello"
# t=s
# t=s.upper()
# print(t)
#****************************************************
# num=input("enter a number")
#
# try:
#     int(num)/0
# except Exception as e:
#     print(e)
#     print("You got a error")
#*********************************************

# a=["hello","hi"]
#
# b="".join(a)
# print(b)
#*******************************************
# a='hello how are you'
#
# b=a.split("e")
# print(b)
#*******************************


# print(ord("a"))
#*******************************

# print(chr(977))
#*******************************

#
# a=[10,20,30]
# print(a)
# b=a.copy()
# a.append(40)
# print(a)
# print(b)
#*******************************

# a=[10,20,30]
# print(a)
# b=a
# a.append(40)
# print(a)
# print(b)
#*******************************

# l=[]
# print(type(l))
#*******************************

# t=(1,)
# print(type(t))
##*******************************

# s=set()
# print(type(s))
##*******************************

# d={}
# print(type(d))
#*******************************


# *
# * *
# * * *

# for i in range(1,4):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
#*******************************


# A
# A B
# A B c

# num=65

# for i in range(1,4):
#     for j in range(1,i+1):
#         print(chr(num),end=" ")
#         num=num+1
#     print()
#*******************************

# for i in range(1,4):
#     for j in range(1,i+1):
#         print(chr(num),end=" ")
#     print()
#     num = num + 1
#*******************************

# def fact_num(num):
#     if num==1:
#         return 1
#     else:
#          return num*fact_num(num-1)
# x=fact_num(4)
# print(x)
#*******************************

# num=5
# fact=1
# for i in range (1,num+1):
#     if i==1:
#         print(i)
#     else:
#         fact=fact*i
# print(fact)
#*******************************



# class A:
#     count=0
#     def __init__(self):
#         A.count=A.count+1
#
#
# a1=A()
# a2=A()
# a3=A()
#
# print(A.count)
#*******************************


# s="hhyuttyy"
# rev=""
#
# for i in s:
#     rev=i+rev
# print(rev)
#*******************************

# a=[10,20,30,10,20]
# b=[]
# dup=[]
#
# for i in a:
#     if i not in b:
#         b.append(i)
#     else:
#         dup.append(i)
# print(b)
# print(dup)
##*******************************
# a=1234
# rev=""
#
# for i in str(a):
#     rev=i+rev
# print(int(rev))
#*******************************

# a=1234
# rev=""
# while a>0:
#     last= a%10
#     rev=rev+str(last)
#     a=a//10
# print(rev)
#*******************************

# a=1234
# sum=0
#
# while a>0:
#     last=a%10
#     sum=sum+last
#     a=a//10
# print(sum)
##*******************************

# a="priya abc"
# rev=""
#
# b=a.split()
#
# for i in b[1]:
#     rev=i+rev
#
# print(b[0]+" "+rev)
#**************************fibanocii***********************
# def fib(n):
#     if n <= 1:
#         return n
#     return fib(n-1) + fib(n-2)
#
# # Print first 10 Fibonacci numbers
# for i in range(10):
#     print(fib(i))
#*******************************


# num=7
#
# if num<=1:
#     print("not a prime number")
# else:
#     for i in range(2,num):
#         if num%i==0:
#             print("not a prime")
#             break
#     else:
#         print("prime")

#***************removing special characters*****************
# s="hello@ * %( ) ! how  are you??"
#
# clean=re.sub(r'[^\w\s\s+]',"",s)
# print(clean)
#*******************************


# s='tfrd@drfr.gf'
# mail=re.fullmatch("[a-zA-z0-9]*@[a-zA-Z]*.[a-zA-z]*",s)
# if mail!=None:
#     print("valid")
# else:
#     print("invalid")
#
#*********reading a file***********************
# with open("loaction","r") as file:
#     file.read()


# class Money():
#
#     def __init__(self,owner,balance=0):
#         self.owner=owner
#         self.balance=balance
#
#     def deposit(self,amount):
#         self.balance=amount+self.balance
#         print(self.balance)
#
#     def withdrawal(self,amount):
#         if amount>self.balance:
#             print("enter valid amount")
#         else:
#             self.balance-=amount
#             print(f"amount withdrawal is {self.balance}")
# m=Money("Diya",1000)
# m.deposit(300)
# m.withdrawal(200)

# *****************Copy content from one file to another***************
# source="source.txt"
# dest="dest.txt"
#
# with open(source,"r") as r_file:
#     content=r_file.read()
#
# with open(dest,"w") as d_file:
#     d_file.write(content)

# **********************finding a longest line in a file************
# filename="file.txt"
# longest=""
#
# with open(filename,"r") as file:
#     for line in file:
#         if len(line) >len(longest):
#             longest=line


# ***********raising a exception************************8
# class UnderAge(Exception):
#     pass
#
# age=16
#
# try:
#     if age<18:
#         raise UnderAge ("age must below above 18")
# except UnderAge as e:
#     print(e)


# *********adding zeros to the end**********
# s=[2,0,5,8,0,7]
# zero=0
# result=[]
#
#
# for d in s:
#     if d==0:
#         zero +=1
#     else:
#         result.append(d)
#
# result.extend([0]*zero)
# print(zero)
# print(result)

# *****to check list sorted or not**********
# lst=[1,2,3,4]
#
# if lst==sorted(lst):
#     print("sorted")
# else:
#     print("not sorted")
#
#**************removing the targeted number******************8

# lst=[1,2,2,2,4,3]
# target=2
# result=[]
#
# for d in lst:
#     if d!= target:
#         result.append(d)
# print(result)

#***********************DECORATOR******************

# def my_decorator(func):
#     def wrapper():
#         print("before execution")
#         func()
#         print("after exceution")
#     return wrapper()
#
# @my_decorator
# def say_hello():
#     print("Helllo")


# def my_decorator(func):
#     def wrapper(*args,**kwargs):
#         result=func(*args,**kwargs)
#         return result
#     return wrapper
#
# @my_decorator
# def add(a,b):
#     return a+b
# print(add(2,7))
#
# def add(a,b):
#     return a-b
# print(add(2,7))

# #**********************reverse only middle of the string but not first and last***************
# s="priyabb"
#
# first=s[0]
# last=s[-1]
# middle=""
#
# for i in range(len(s)-2,0,-1):
#     middle=middle+s[i]
#
# print(first+middle+last)

#**********************reverse only first and last but not middle one***************

# s="priyabb"
#
# first=s[-1]
# last=s[0]
# print(first+s[1:6]+last)

#***************************a3b2c1************************88888
# s="aaabbbeeeeuuubc"
# res=""
# count=1
#
# for i in range(1,len(s)+1):
#     if i<len(s) and s[i]==s[i-1]:
#         count+=1
#     else:
#         res=res+s[i-1]+str(count)
#         count=1
# print(res)
# ***************************************************************


#*******************************removing punctuation********************************
# s="Hello! ho are you doing??"
# t=""
#
# for i in s:
#     if i.isalpha() or i.isspace():
#         t+=i
# print(t)
#***********************************
# s="priyabb"
#
# first=s[0]
# last=s[-1]
# middle=""
#
# for i in range(len(s)-2,0,-1):
#     middle+=s[i]
#
# print(first+middle+last)

#*******************************find misiing number*********************
# l=[1,2,3,4,6]
# n=len(l)+1
# total=n*(n+1)//2
# res=total-sum(l)
# print(res)
#************************************sorting a list***********
# l=[40,50,10,30]
#
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]>l[j]:
#             l[i],l[j]=l[j],l[i]
# print(l)

#**********find the sum of natural numbers**************

# def NNS(n):
#     if n<=1:
#         return n
#     else:
#         return n+NNS(n-1)
# print(NNS(5))
#****************second largest number in a list***************
# d = [20, 40, 50,60]
# first = second = float('-inf')
# for num in d:
#     if num > first:
#         second = first
#         first = num
#
#
#     elif num > second and num != first:
#         second = num
# print(second)
#********************aaaabbbcc******************888888
# s="a4b3c2"
# res=""
#
# for i in range(0,len(s),2):
#     chr=s[i]
#     count=int(s[i+1])
#     res=res+chr*count
# print(res)
#**********************to remove duplicates in string****************
# s = "pppqrtyu"
# uni = ""
# dup = ""
# 
# for i in s:
#     if i not in uni:
#         uni = uni + i
#     else:
#         dup = dup + i
#
# print(dup)
# print(uni)

# #******increase each letter by 1*******
# s="ABC"
# count=1
# res=""
#
# for i in s:
#     count=count+1
#     res=res+i*(count)
#     count=1
# print(res)
#
# ***first non repeating character in a string***************
# s = "aabbccdde"
# d = {}
#
# for i in s:
#     d[i] = d.get(i, 0) + 1
#
# for ch in s:
#     if d[ch] == 1:
#         print(ch)



#**************move all number to end**************

# l = ['a',1,'b',2,'c',3]
# numbers=[]
# letters=[]
#
# for i in l:
#     if isinstance(i,int):
#         numbers.append(i)
#     else:
#         letters.append(i)
#
# print(letters+numbers)


# print("welcome","home","yes",sep=" ,")
# print("welcome","home","yes",sep=" ,",end="@@");print("hello","123",sep="##",end="$$")
# fname=input("enter first name")
# print(fname)
#
# lname=input("enter last name")
# # print(lname)
# # print(fname+lname)
#
# fname=int(input("enter first name"))
# lname=float(input("enter last name"))
# print(fname+lname)

#***********************************888
# s="Hello java"
# rev=[]
# d=s.split()
# for i in d:
#     rev.append(i[::-1])
# print(" ".join(rev))
#***************prime number**********

# for num in range(1, 21):
#     if num > 1:  # Prime numbers are greater than 1
#         for i in range(2, num):
#             if num % i == 0:
#                 break
#         else:
#             print(num)

#**************sub tuple************
# t=((((1,2),3),4),5)
#
# def add_num(data):
#     total=0
#
#     for item in data:
#         if isinstance(item,tuple):
#             total=total+add_num(item)
#         else:
#             total+=item
#     return total
# print(add_num(t))

#*****************to print all zeros to left side*********
# s="3050902"
# zero=""
# num=""
#
# for i in s:
#     if i=="0":
#         zero+=i
#     else:
#         num+=i
# print(zero+num)

#****************dictionary problem**

# d={"a":1,"b":None,"c":3}
# s={}
#
# # for i in d:
# #     if d[i] is not None:
# #         s[i]=d[i]
# # print(s)
#
# for k,v in d.items():
#     if v is not None:
#         s[k]=v
# print(s)

# def number_generator():
#     yield 1
#     yield 2
#     yield 3
# for num in number_generator():
#     print(num)



# @pytest.mark.parameterize("num1,num2,expected",[(1,2,3),(3,4,7)])
#
# def check(num1,num2,expected):
#     assert num1+num2==expected
#
# def are_anagrams(s1, s2):
#     return sorted(s1) == sorted(s2)


#***********abs min difference between two numbers*******************

# l = [40, 10, 30, 20]
# min_diff = float('inf')
#
# for i in range(len(l)):
#     for j in range(i + 1, len(l)):
#         diff = abs(l[i] - l[j])
#
#         if diff < min_diff:
#             min_diff = diff
# print(min_diff)


#********************Triangle pattern*******************
# for i in range(1, 6):
#     for j in range(i, 5):
#         print(" ", end=" ")
#
#     for k in range(1, i * 2):
#         print("*", end=" ")
#     print()

#*******************daimond pattern*********************
# for i in range(1, 6):
#     for j in range(i, 5):
#         print(" ", end=" ")
#
#     for k in range((i * 2) - 1):
#         print("*", end=" ")
#     print()
#
# for i in range(4, 0, -1):
#     for j in range(5, i, -1):
#         print(" ", end=" ")
#
#     for k in range((i * 2) - 1):
#         print("*", end=" ")
#     print()

#*****flatten the list**************
#
# l = [[[1, 2], 3], 4]
# lst_flat = []
#
#
# def flatten(d):
#     for i in d:
#         if isinstance(i, list):
#             flatten(i)
#         else:
#             lst_flat.append(i)
# flatten(l)
# print(lst_flat)

#************make first and last letter as capitalize***************

# s = "welcome to python"
#
# result = ""
# length = len(s)
# count = 0
#
# for i in s:
#     count = count + 1
#
#     if count == 1 or count == length:
#         result = result + i.upper()
#     else:
#         result = result + i
# print(result)

#*****interchange key and value in a dictionary***************
# d={"a":1,"b":None,"c":3}
# res={}
#
# for k,v in d.items():
#     res[v]=k
# print(res)

#********************* make middle in upper case and first and last letter in lower case***********************
# s = "welcome to python"
#
# result = ""
# length = len(s)
# count = 0
#
# for i in s:
#     count = count + 1
#
#     if count == 1 or count == length:
#         result = result + i
#     else:
#         result = result + i.upper()
# print(result)
#********************find the occurence of each word in a string and print in sorted order***********************

# text = """Diya asked, 'Are you coming to the meeting (scheduled at 10 AM), or will you join later?'
# Her manager replied, 'I might be late, but "Diya" I will join (don’t worry), okay?'
# Everyone wondered, "Diya" 'Will the client accept the proposal, or ask for changes (again)?'"""
#
# # Step 1: Remove special characters and extract words
# words = re.findall(r'\b\w+\b', text.lower())
#
# # Step 2: Count occurrences
# word_count = {}
#
# for word in words:
#     word_count[word] = word_count.get(word, 0) + 1
#
# # Step 3: Sort by word (alphabetical order)
# sorted_words = sorted(word_count.items())
#
# # Step 4: Print result
# for word, count in sorted_words:
#     print(word, ":", count)

#********************************find the second largest word in a string***********************

# s = "Priya hi how are you"
#
# words = s.split()
#
# first = ""
# second = ""
#
# for word in words:
#     if len(word) > len(first):
#         second = first
#         first = word
#     elif len(word) > len(second) and word != first:
#         second = word
#
# print(second)


















































































































































