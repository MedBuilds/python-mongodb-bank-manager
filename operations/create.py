from database import col

def create():
    account_id = list(col.aggregate([{"$group": { "_id":"null", "max": {"$max":"$_id"}}}]))
    account_id = account_id[0]["max"]+1 if account_id else 1
    account_number = list(col.aggregate([{"$group": { "_id":"null", "max": {"$max":"$NumeroCpt"}}}]))
    account_number = account_number[0]["max"] + 1 if account_number else 1

    account_type = input('The type of the account (epargne / courant) : ')
    solde_initial = float(input('The initial solde : '))
    cin = input('The client CIN : ')
    fname = input('The client First Name : ')
    lname = input('The client Last Name : ')

    col.insert_one({"_id":account_id, "NumeroCpt":account_number, "TypeCpt":account_type, "solde":solde_initial, "client" : {"CIN":cin, "nom":lname, "prenom":fname} } )
    print('Account added successfully!')