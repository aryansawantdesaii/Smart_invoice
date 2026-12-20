class client:
    def __init__(self,name,email,ph_no,company_name):
        self.name=name
        self.email=email
        self.ph_no=ph_no
        self.company_name=company_name
        
    def display_details(self):
            print(self.name)
            print(self.email)
            print(self.ph_no)
            print(self.company_name)
        
clien1= client("Nike","Nike@gmail.com",123456789,"nike")
clien2= client("adidas","adidas@gmail.com",234567898,"adidas")

clien1.display_details()