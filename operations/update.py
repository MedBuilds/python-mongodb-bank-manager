from database import col

def update():
    account_number = int(input('The account number :'))

    exist = list(col.aggregate([{"$match":{"NumeroCpt":account_number}}]))
    if len(exist):
        account_type = input('The new type of the account (epargne / courant) : ')
        solde = float(input('The new solde : '))
        cin = input('The new client CIN : ')
        fname = input('The new client First Name : ')
        lname = input('The new client Last Name : ')

        result = col.update_one({"NumeroCpt":account_number},{"$set" : {"NumeroCpt": account_number, "TypeCpt": account_type, "solde": solde,"client": {"CIN": cin, "nom": lname, "prenom": fname}}})
        if result.modified_count > 0 : print('Account updated successfully!')
        else : print('Account update failed!')
    else:
        print('No accounts found.')