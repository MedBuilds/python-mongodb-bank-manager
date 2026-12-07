from database import col

def read():
    accounts = list(col.aggregate([]))
    if len(accounts) == 0 :
        print("No accounts for now!")
    else:
        print('ID\t | Account Number \t | Account Type\t\t | Balance\t\t | Client\'s CIN\t\t | First Name \t | Last Name')
        for account in accounts:
            print(account['_id'],'\t |',account['NumeroCpt'],'\t\t\t\t |',account['TypeCpt'],'\t\t\t |',account['solde'],'\t\t |',account['client']['CIN'],'\t\t\t |',account['client']['prenom'],"\t\t |",account['client']['nom'])