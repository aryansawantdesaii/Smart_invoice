class invoice:
    def __init__(self,invoice_id,total_amount,paid_amount):
        self.invoice_id =invoice_id
        self.total_amount =total_amount
        self.paid_amount=paid_amount
        
    def outstanding_balance(self):
        return self.total_amount - self.paid_amount
    
    def add_payment(self,amount):
        self.amount=amount
        
    
        self.paid_amount=self.paid_amount+ self.amount
        return self.paid_amount
        
    def payment_status(self):
        if self.paid_amount==0:
            return("unpaid")
        elif (self.paid_amount ==self.total_amount):
            return("amount paid!")
            
        elif (0<self.paid_amount>self.total_amount):
            return("partially paid")
            
        else:
            return("partially paid")
        
invoice1 =invoice(101,2000,1500)
invoice1.add_payment(500)
print(invoice1.outstanding_balance())

print(invoice1.payment_status())
