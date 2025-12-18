""" list """
#..........insert...........
#student_list =['sagar','shashank','ajay']
#student_list.insert(0 , 'naveen')
#print(student_list)

#student_list =['sagar','shashank','ajay']
#student_list.append('naveen)
#print(student_list)

#student_list =['sagar','shashank','ajay']
#newstudent_list=['appu','mice']
#student_list.extend(newstudent_list)
#print(student_list)
#-------------------------------------------------------------------------


"""student_list =['sagar','shashank','ajay']
newstudent_list=['appu','mice']
student_list.append(newstudent_list)
student_list[0]='ravi'
newstudent_list[0]='ashu'
student_list=student_list.extend(newstudent_list)
print(student_list)"""

"""student_list =['sagar','shashank','ajay']
student_list.insert(0 , 'naveen')
student_list.replace[1][0]('s','c')
print(student_list)
#student_list=student_list.replace('n','c')
#print(student_list)"""

"""student_list =['sagar','shashank','ajay']
newstudent_list=['appu','mice']
student_list.extend(newstudent_list)
student_list[0]=newstudent_list
student_list[0].extend(newstudent_list)
print(student_list)"""

#-----------------------------------------------------------------------


"""student_list =['sagar','shashank','ajay']
#student_list.pop(2)
print(student_list.pop(2))
print(student_list)"""

"""student_list =['sagar','shashank','ajay']
student_list.clear()
print(student_list)"""

"""student_list =['sagar','shashank','ajay']
student_list.sort(reverse=True)
print(student_list)"""

"""student_list =['sagar','shashank','ajay']
student_list.reverse
print(student_list)"""

"""student_list =['sagar','shashank','ajay']
newstudent_list=['appu','mice']
newstudent_list=student_list.copy()
print(newstudent_list)"""

#....................................sets......................................


#car_brands={'shashank','sagar','mohith'}
#print(car_brands)

#student_list ={'sagar','shashank','ajay','shashank'} 
#print(student_list)

#boolean_val={true,false,}

"""student_list ={'sagar','shashank','ajay','shashank'}
student_list.discard('shashank')
print(student_list)"""

"""student_list ={'sagar','shashank','ajay'}
new_student_list={'appu','abd'}
student_list.update(new_student_list)
#student_list=student_list.intersection(new_student_list)
#student_list=student_list.union(new_student_list)
print(student_list)"""


#------------------dictionary type------------------------------------

sample_dict = {
'key1' : 'value1',
'key2' : 'value2',
'key3' : 'value3',
'key4' : {
    'key5' : 'value5',
    'key6' : 'value6',
    'key7' : 'value7',
    'key8' : 'value8'
        }
}
#print(sample_dict.items())# key(),value()
#print(sample_dict.keys()),type(sample_dict.key()))
#...................................................

"""sample_dict1 = {
'key1' : 'value1',
'key2' : 'value2',
'key3' : 'value3',
'key4' : {
    'key5' : 'value5',
    'key6' : 'value6',
    'key7' : 'value7',
    'key8' : 'value8'
        }
}
sample_dict2 = {
'key5' : 'value1',
'key6' : 'value7',
'key7' : 'value9',
'key8' : 'value8'
}"""

#sample_dict['key4']={} #output (),(),()

#sample_dict.setdefault('key10' , 'value10')# insert the key10,value10
#print(sample_dict)

#a, b, c, d = sample_dict.items()
#print(a[0], b[0], c[1], d[1])

#print(sample_dict.items(),type(sample_dict.items()))#show all keys and values

#print('key4' in sample_dict.keys()) # true , false

#sample_dict1.update(sample_dict2)
#print(sample_dict1)

sample_dict = {
'key1' : 'value1',
'key2' : 'value2',
'key3' : 'value3',
'key4' : {
    'key5' : 'value5',
    'key6' : 'value6',
    'key7' : 'value7',
    'key8' : 'value8'
        }
}

#sample_dict['key4'] = 'value7'
#print(sample_dict)

#a= sample_dict.popitem()
#print(a)
#print(sample_dict)

#sample_dict.clear()
#print(sample_dict)

#a=sample_dict.copy()
#sample_dict['key5']='value5'
#print(sample_dict)

#sample_keys =['key1','key2','key3']
#value=10
#a=dict.fromkeys(sample_keys, value)
#print(a)

#-----------type casting---------------

#-------------boolean--------------------------
 
#print(bool('shashank'>'sagar'))


#print(input('enter the number'))

#a='shashank gowda'
#print(dic(a))


#------match----------
#day=int(input('enter day'))
#month=str(input('enter month'))

if day==21 and month=='aug':
 print('my brd')
else:
 print('not brd')"""

"""match month:
 case 'August':
    if day==21:
     print('my brd')
 case _:
    print('not brd')"""

#-----------------------------loops--------------------------------------------------

#while                                         

#i=0

while i<6:
	i=i+1
	print(i)
	if i<3:
		continue
	else:
		break



#-------for loop--------------------
  
#for x in range(0,10):
	#print(x)
	#if x==3:
		#continue
                #break
#------------key arbitary	
	
"""def name_stu(** s):
	print(s)

name_stu(a='sag',b='sha')"""
  
#-------------------function------------
 
 def name_stu():
	a=100
	b=200
	c=a+b
	return c
ans=name_stu()
print(ans)
  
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

#----------------------------recursive function-----------------------------------------------

"""def factorial_fun(n):
	if n==0 or n==1:
		n==1
	else:
		n=n*factorial_fun(n-1)
	return n
print(factorial_fun(10))


print(factorial_fun.__name)
print(factorial_fun.__doc__)
print(factorial_fun.___defaults___)
print(factorial_fun.__code____)"""

#---------------------decoreter-------------------------------

"""def my_name(func):
	def wrapper():
		print('before the fuction')
		func()
		print('after the function')
	return wrapper
@my_name
def say_hello():
	print('hello world')
say_hello()"""

#--------------------sorted--------------------------------------------------


#students=[('sagar'),('shashank'),('chethan'),('ravi')]
#print(sorted(students, key=lambda student_element: len(student_element)))


#----------------lambda function--------------------------------------

"""x=lambda a,b:a+b
print(x(10,20))

name=[1,3,4,6,7,8,2]
even=list(filter(lambda n:n%2==0))
print(even) """

#----------------file system----------------
import os
#a=open("file1.txt",'x')
os.remove('file1.txt')

