#Method 1
# expense1 = {"Amount":250.00,"Category":"Food","Note":"Lunch"}
# expense2 = {"Amount":400.00,"Category":"Travel","Note":"Thiruchedur"}
# expense3 = {"Amount":700.00,"Category":"Movies","Note":"Ghilli"}


# Expenses = [expense1,expense2,expense3]

# for expense in Expenses:
#     print(f"{expense["Amount"]} - {expense["Category"]} - {expense["Note"]}")
#Method 1

#Method 2

# def user_options():
#     print('1. Add Expense')
#     print('2. Show Expenses')
#     print('3. Quit')
#     userEnteredOption = int(input('Please Select any one option : '))
#     userActions(userEnteredOption)

# def userActions(userEnteredOption):
    
#             if userEnteredOption==1:
#                 print('Test1')
#                 user_options()
                
#             elif userEnteredOption==2:
#                 print('Test2')
#                 user_options()
#             elif userEnteredOption==3:
#                  return;
#             else : 
#                 print('Select correct value')

# try : 
#     user_options()
    
    
# except ValueError:
#     print('Enter a Integer');


#Method 2


#Method 3

    
           

userEnteredOption = 0
expenses=[]

while userEnteredOption != 3:
            try : 
                print('1. Add Expense')
                print('2. Show Expenses')
                print('3. Quit')
                userEnteredOptiontemp = int(input('Please Select any one option : '))
                if userEnteredOptiontemp==1:
                 try :
                     inputAmount = float(input('Please Enter the Amount:'))
                     inputCategory = input('Please Enter the Category:')
                     inputNote = input('Please Enter the Note:')
                     tempdict = {"Amount":inputAmount,"Category":inputCategory,"Note":inputNote}
                     expenses.append(tempdict)

                 except ValueError:
                     print('Enter Correct Value')
                      
                             
                elif userEnteredOptiontemp==2:
                    for expense in expenses:
                      print(f"{expense['Amount']} - {expense['Category']} - {expense['Note']} ")
                
                elif userEnteredOptiontemp==3:
                    userEnteredOption=3
                    print('End')
                    break
                else : 
                   print('Select correct value')

            except ValueError:
               print('Enter a Integer')
    
        

#Method 3