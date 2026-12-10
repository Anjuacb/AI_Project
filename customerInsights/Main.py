customer={
    "CustomerName":"Anju",
    "Customer_Id":"C1002",
    "Annual+_Income":90000,
    "creditScore":745
}

def get_customer_details(customer_id):
    if(customer_id==customer["Customer_Id"]):
        return customer
    return "customer doesn't exist"

print(get_customer_details("C1002"))

