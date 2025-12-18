#------match----------
day=int(input('enter day'))
month=str(input('enter month'))

if day==21 and month=='aug':
 print('my brd')
else:
 print('not brd')

match month:
 case 'August':
    if day==21:
     print('my brd')
 case _:
    print('not brd')
