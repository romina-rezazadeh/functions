def search_customers(x):
    customers=['09121234','09131234','09111234','09101234']
    if x in customers:
        return True
    else:
        return False   
    
i=input('please enter a phone number:')
result= search_customers(i)
if result:
    print('Yes, The customers Exists')
else:
    print('NO, The customers does not Exist')