#------------------dictionary type------------------------------------

"""sample_dict = {
'key1' : 'value1',
'key2' : 'value2',
'key3' : 'value3',
'key4' : {
    'key5' : 'value5',
    'key6' : 'value6',
    'key7' : 'value7',
    'key8' : 'value8'
        }
}"""
#print(sample_dict.items())# key(),value()
#print(sample_dict.keys()),type(sample_dict.key()))
#...................................................

"""alien_0 = {'color': 'green', 'points': 5}

alien_0['x'] = 0
alien_0['y'] = 25
alien_0['speed'] = 1.5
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

sample_dict['key4'] = 'value7'
print(sample_dict)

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

