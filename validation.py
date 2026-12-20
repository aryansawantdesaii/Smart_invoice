def get_valid_quantity():
 while True:
    try:
      quantity =int (input("Enter quantity: "))
      print(quantity)

      if quantity>0:
            print(" valid quantity")
            return # break got replaced by return because return exits code And returns value back
      else:
             print("enter A positive no")
             

    except ValueError:
        print("Enter a valid number")
   