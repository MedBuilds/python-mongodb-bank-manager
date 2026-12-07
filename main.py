# from operations.read import read
# from operations.search import search
# from operations.create import create
# from operations.update import update
# from operations.delete import delete
# rom operations.deposit import deposit
# from operations.withdrawal import withdrawal

while True:
    print('\n------------ MENU ------------')
    print('[1] View accounts')
    print('[2] Find an account')
    print('[3] Create account')
    print('[4] Update account')
    print('[5] Delete account')
    print('[6] Make a deposit')
    print('[7] Make a withdrawal')
    print('[0] Leave')
    print('------------------------------')

    choice = input("What's ur choice? : ")

    match choice :
        # case "1" : read()
        # case "2" : search()
        # case "3" : create()
        # case "4" : update()
        # case "5" : delete()
        # case "6" : deposit()
        # case "7" : withdrawal()
        case "0" :
            print('Goodbye! Have a great day!')
            break
        case _ : print('Invalid choice!')