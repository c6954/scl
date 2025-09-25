#1
import sympy as sy
import math
x=sy.symbols('x')
lst=[0,1,2,3]
lst1=[1,2,9,28]
lst2=[]
lst3=[lst1[0]]
for i in range(len(lst1)-1):
    for j in range(1,len(lst1)):
        lst2.append(lst1[j]-lst1[j-1])
    lst3.append(lst2[0])
    lst1=lst2[:]
    lst2=[]
p=(x-lst[0])/(lst[1]-lst[0])
ans=p
print(lst3)
final=lst3[0]
for i in range(1,len(lst3)):
    final+=ans*lst3[i]/math.factorial(i)
    ans*=(p-i)
print(final.simplify())
print(final.subs(x,2.5))
