def name(n):
    out=0
    store=n
    while n>0:
        rem=n%10
        out=out*10+rem
        n=n//10
    if store==out:
        return("palindrome number")
    else:
        print("not a palindrome number")
n=int(input("enter any number:"))
print(name(n))