#-------------------function------------
 
"""def name_stu():
	a=100
	b=200
	c=a+b
	return c
ans=name_stu()
print(ans)"""
from reprlib import recursive_repr


def simple_no(p,q,/,*,t,e):
	r=p+q
	res=t*e
	return r,res
ans=simple_no(10,20,t=10,e=20)
print(ans)


"""def cars(car_brand='kia',bike_brand='rx'):
	sen=f"my car is {car_brand  }and my bike is {bike_brand}"
	return sen
a=cars('shift','RE')
print(a)"""
recursive_function
def factorial_fun(n):
	if n==0 or n==1:
		n==1
	else:
		n=n*factorial_fun(n-1)
	return n
print(factorial_fun(10))


print(factorial_fun.__name)
print(factorial_fun.__doc__)
print(factorial_fun.___defaults___)
print(factorial_fun.__code____)

