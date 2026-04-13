"""
    User interface for module currency

    When run as a script, this module prompts the user for two currencies and
    an amount. It prints out the result of converting the first currency to
    the second.

    Author: ABDALLAH GAZAL
    Date:   SEPTEMBER 22, 2025"""


import a1
src=input('Enter old currency: ')
dst=input('Enter new currency: ')
amt=input('Enter currency amount: ')
amt=float(amt)
result=a1.exchange(src,dst,amt)
print('You can exchange '+str(amt)+' '+src+' for '+str(result)+' '+dst+'.')
