#....................................sets......................................


#car_brands={'shashank','sagar','mohith'}
#print(car_brands)

#student_list ={'sagar','shashank','ajay','shashank'} 
#print(student_list)

#boolean_val={true,false,}

"""student_list ={'sagar','shashank','ajay','shashank'}
student_list.discard('shashank')
print(student_list)"""

student_list ={'sagar','shashank','ajay'}
new_student_list={'appu','abd'}
#student_list.update(new_student_list)
student_list=student_list.intersection(new_student_list)
#student_list=student_list.union(new_student_list)
print(student_list)

