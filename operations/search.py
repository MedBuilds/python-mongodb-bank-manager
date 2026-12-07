from database import col

def search():
    account_number = int(input("The account number : "))
    account = list(col.aggregate([{"$match": { "NumeroCpt":account_number}}]))
    if len(account) == 0:
        print("No matching account found.")
    else:
        print(
            'ID\t | Account Number \t | Account Type\t\t | Balance\t\t | Client\'s CIN\t\t | First Name \t | Last Name')
        for a in account:
            print(a['_id'], '\t |', a['NumeroCpt'], '\t\t\t\t |', a['TypeCpt'], '\t\t\t |', a['solde'], '\t\t |', a['client']['CIN'], '\t\t\t |', a['client']['prenom'],"\t\t |", a['client']['nom'])

