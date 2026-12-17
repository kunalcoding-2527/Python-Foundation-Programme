correct_Email = "kunalbhosale2007@gmail.com"
correct_Password = "Kunal@123"
wallet= 1000.0
metro_Cities = {"Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata"}
email = input("Enter Your Email:").strip()
password = input("Enter Your Password:").strip()
if email== "" or password== "":
    print("Email and Password Cannot Be Empty!!")
elif email==correct_Email and password==correct_Password:
    print("Login Successful!!")
    order_Amount = float(input("Enter The Order Amount: Rs."))
    if order_Amount>wallet:
        moreAmount = order_Amount-wallet
        print(f"Insufficient Balance in Wallet!! You need Rs.{moreAmount} more.")
    else:
        city = input("Enter Your City:").strip().title()
        if city in metro_Cities:
            print("Delivery in 2 Days!!")
        else:
            print("Delivery in 5 Days!!")
        remaining_Balance = round(wallet - order_Amount, 2)
        print(f"Remaining Balance in Wallet: Rs.{remaining_Balance}")
else:
    print("Invalid Email or Password!!")


    



   

