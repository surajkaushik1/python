n = eval(input("enter the number = "))
a = 0;
b = 1;
print("fibonacci series are = ");
for i in range(n):
    print(a,end=" ")
    c =a+b;
    a = b;
    b= c;