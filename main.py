from cal import calculate_discount
from user_input import get_services
# service =[
#     {"name":"instagram reel","quantity":2,"price":5000},
#     {"name":"instagram Story","quantity":3,"price":1000},           #hardcoded
#     {"name":"product photography","quantity":4,"price":500}
# ]

service = get_services()

grand_total=0

for services in service:
    total = services["quantity"]* services["price"]
    print(total)
    grand_total= grand_total+total




print("your Grandtotal is ",grand_total)

print("your discounted value is ",calculate_discount(grand_total,10))