from database import col

def delete():
    account_number = int(input('The account number :'))

    exist = list(col.aggregate([{"$match": {"NumeroCpt": account_number}}]))
    if len(exist):
        result = col.delete_one({"NumeroCpt": account_number})
        if result.deleted_count > 0:
            print('Account deleted successfully!')
        else:
            print('Account deletion failed!')
    else:
        print('No accounts found.')