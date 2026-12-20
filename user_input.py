def get_services():
    services=[]

    n=int(input("enter How many services you want: "))
    for i in range (n):
        service_name=input("Enter service name: ")
        quantity_need=int(input("Enter Quantity: "))
        price_Quantity=float(input("Enter Price: "))
        services.append({
            "name":service_name,
            "quantity":quantity_need,
            "price":price_Quantity
        })

    return services

