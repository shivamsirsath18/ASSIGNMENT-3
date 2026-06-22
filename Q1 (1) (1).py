# accepting the value and return their mult..

def mult(no1,no2):
    ans=no1*no2
    return ans
def main():
    no1=int(input("enter no. 1 :"))
    no2=int(input("enter no. 2 :"))
    ret=mult(no1,no2)
    print("multiplication is :",ret)

if __name__=="__main__":
    main()    
