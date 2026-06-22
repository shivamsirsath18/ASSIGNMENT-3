#print

def add():
     no1=int(input("enter no. 1 :"))
     no2=int(input("enter no. 2 :"))
     ans = no1+no2
     print(ans)


"""in this case the answer is getting directly printed on console......the value we cannot use further as it is not returned"""

#return

def add():
     no1=int(input("enter no. 1 :"))
     no2=int(input("enter no. 2 :"))
     ans = no1+no2
     return ans 

"""in this case the calculated output is being returned , not getting printed on console.......we can use this value further if required """

