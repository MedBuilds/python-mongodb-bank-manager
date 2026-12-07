from database import col
from datetime import datetime

def deposit():
    account_number = int(input('The account number :'))

    exist = list(col.aggregate([{"$match": {"NumeroCpt": account_number}}]))
    if len(exist):
        amount = float(input('The amount :'))
        if amount > 0 :
            num_op = list(col.aggregate([
                {"$match": {"NumeroCpt": account_number}},
                {"$unwind": "$Depots"},
                {"$group": {"_id": "$NumeroCpt", "max": {"$max": "$Depots.numop"}}}
            ]))
            num_op = num_op[0]["max"] + 1 if num_op else 1
            date_op = datetime.now().date().isoformat()
            result = col.update_one({"NumeroCpt":account_number},
                                    {"$push": {"Retrait": {"numop": num_op, "dateop": date_op, "montant": amount}}, "$inc": {"solde": amount}})
            if result.modified_count > 0 : print('Desposit completed successfully!')
            else : print("Desposit failed!")
        else :
            print('Amount must be greater than zero.')
    else:
        print('No accounts found.')