"""
    Test script for module a1

    When run as a script, this module invokes several procedures that
    test the various functions in the module a1.

    Author: ABDALLAH GAZAL (amg526)
    Date:   SEPTEMBER 19,2025
"""

import introcs
import a1


def testA():
    """
    Test procedure for Part A:
    This a function to test two other functions(before_space and after_space).
    All test variables for after_space will have an 'a' as a suffix to '+
    'differentiate it from before_space test variables'
    """
    #testing a simple case with space in between for before_space
    test1=a1.before_space('a pen')
    introcs.assert_equals('a',test1)

    #testing a simple case with space in between for after_space
    test1a=a1.after_space('a pen')
    introcs.assert_equals('pen',test1a)


    #testing a simple case with space infront of a string for before_space
    test2=a1.before_space(' before')
    introcs.assert_equals('',test2)

    #testing a simple case with space infront of a string for after_space
    test2a=a1.after_space(' before')
    introcs.assert_equals('before',test2a)

    #testing a simple case with space after a string for before_space
    test3=a1.before_space('afterwards ')
    introcs.assert_equals('afterwards',test3)

    #testing a simple case with space after a string for after_space
    test3a=a1.after_space('afterwards ')
    introcs.assert_equals('',test3a)

    #testing a case with more than one space in the string for before_space
    test4=a1.before_space('let me be')
    introcs.assert_equals('let',test4)

    #testing a case with more than one space in the string for after_space
    test4a=a1.after_space('let me be')
    introcs.assert_equals('me be',test4a)


    #testing a case with two adjacent spaces for before_space
    test5=a1.before_space('let  tuce')
    introcs.assert_equals('let',test5)

    #testing a case with two adjacent spaces for after_space
    test5a=a1.after_space('let  tuce')
    introcs.assert_equals(' tuce',test5a)





def testB():
    """
    Test procedure for Part B:
    This is a test procedure for the functions first_inside_quotes,get_old,
    get_new and has_error. The suffices 'o', 'n' and 'e' has been added to
    differentite which functions are being tested.
    """
    #testing a simple case with a pair of double quotes
    test1=a1.first_inside_quotes('I "like" you')
    introcs.assert_equals('like',test1)


    #testing a case where the quotes begin the string
    test2=a1.first_inside_quotes('"Stop", she said')
    introcs.assert_equals('Stop',test2)


    #testing an empty string case containing a double quotes
    test3=a1.first_inside_quotes('""')
    introcs.assert_equals('',test3)


    #testing two pairs of adjacent double quotes with no space/letter inbetween
    test4=a1.first_inside_quotes('I "like""love" fruits')
    introcs.assert_equals('like',test4)

    #testing a string with all characters enclosed in double quotes
    test5=a1.first_inside_quotes('"Leave!!!"')
    introcs.assert_equals('Leave!!!',test5)


    #testing a simple case for the get_old function
    test1o=a1.get_old('{ "old":"2 Namibian Dollars", "new":"2 Lesotho Maloti", '
        +'"status":"Success" }')
    introcs.assert_equals('2 Namibian Dollars',test1o)

    #testing a different currency
    test2o=a1.get_old('{ "old":"2.5 United States Dollars", "new":"64.375 Cuban'+
        ' Pesos", "status":"Success" }')
    introcs.assert_equals('2.5 United States Dollars', test2o)

    #testing get_old for when there is an has_error
    test3o=a1.get_old('{ "old":"N/A", "new":"N/A", "status":"Currency amount'+
        ' is invalid." }')
    introcs.assert_equals('N/A',test3o)


    #testing a simple case for the get_new function
    test1n=a1.get_new('{ "old":"2 Namibian Dollars", "new":"2 Lesotho Maloti", '
        +'"status":"Success" }')
    introcs.assert_equals('2 Lesotho Maloti',test1n)

    #testing different currencies for get_new
    test2n=a1.get_new('{ "old":"2.5 United States Dollars", "new":"64.375 Cuban'+
        ' Pesos", "status":"Success" }')
    introcs.assert_equals('64.375 Cuban Pesos', test2n)

    #testing get_new for when there is an has_error
    test3n=a1.get_new('{ "old":"N/A", "new":"N/A", "status":"Currency amount'+
        ' is invalid." }')
    introcs.assert_equals('N/A',test3n)



    #testing a simple case for the has_error function
    test1e=a1.has_error('{ "old":"2 Namibian Dollars", "new":"2 Lesotho Maloti", '
        +'"status":"Success" }')
    introcs.assert_equals(False,test1e)

    #testing a case where there is an invalid amount
    test2e=a1.has_error('{ "old":"N/A", "new":"N/A", "status":"Currency amount'+
        ' is invalid." }')
    introcs.assert_equals(True, test2e)



def testC():
    """
    Test procedure for Part C
    """
    #testing a simple case for currency_response
    test1=a1.currency_response('USD','CUP',2.5)
    introcs.assert_equals('{ "old":"2.5 United States Dollars", "new":"64.375'+
        ' Cuban Pesos", "status":"Success" }',test1)

    #testing currency_response when the currency old is invalid
    test2=a1.currency_response('ABC','USD',1)
    introcs.assert_equals('{ "old":"N/A", "new":"N/A", "status":"Source '
        +'currency code is invalid." }',test2)

    #testing currency_response when the currency new is invalid
    test3=a1.currency_response('USD','ABC',1)
    introcs.assert_equals('{ "old":"N/A", "new":"N/A", "status":"Exchange'+
        ' currency code is invalid." }',test3)

    #testing currency response with a fully spelled currencyinstead of its code
    test4=a1.currency_response('GhanaCedi','USD',100)
    introcs.assert_equals('{ "old":"N/A", "new":"N/A", "status":"Source '
        +'currency code is invalid." }',test4)




def testD():
    """
    Test procedure for Part D:
    This is a test procedure to test the two functions is_currency and exchange.
    The suffix 'c' represents tests for is_currency and 'e' represents test cases
    for the exchange function.
    """
    #testing a simple case for is_currency
    test1c=a1.is_currency('CAD')
    introcs.assert_equals(True,test1c)

    #testing a simple case for exchange function
    test1e=a1.exchange('USD','CUP',2.5)
    introcs.assert_floats_equal(64.375,test1e)

    #testing a fully spelled currency name for is_currency
    test2c=a1.is_currency('UnitedStatesDollars')
    introcs.assert_equals(False,test2c)

    #testing a case where the code is a 3lettered word but invalid
    test3c=a1.is_currency('XYZ')
    introcs.assert_equals(False,test3c)

    #testing a 3 lettered code but in lowercases
    test4c=a1.is_currency('usd')
    introcs.assert_equals(False,test4c)

    #testing an empty string for is_currency
    test6c=a1.is_currency('')
    introcs.assert_equals(False,test6c)


def testE():
    test1=a1.expand_code('USD')
    introcs.assert_equals('United States Dollars',test1)

    test2=a1.expand_code('GBP')
    introcs.assert_equals('British Pounds Sterling',test2)



testA()
testB()
testC()
testD()
testE()
print('Module a1 passed all tests.')
