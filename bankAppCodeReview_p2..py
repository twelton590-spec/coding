# run the following code in your tenerinal 
# Onece you've conflimed the code works, make the following code adjustmeants 


# 1. write coded that wil put 25% of paycheck intto the savingAccount varible 
# 2. write code that bwill put 25% of paycheck into the retirmeantAccount 
# 3. write code that wiull put the reamlining 50 of the paycheck into checkingAccount varible 
# 4. Print what the user will have in each accounnt





def payCheckfill(payrate, hours, paycheck):
                 checkinngAccount = 0 
                 retirmentAccount = 0 
                 savingAccount = 0 
                 checkingAccount = 0
                 paycheck = payrate * hours
                 savingAccount = paycheck * 0.25
                 retirmentAccount = paycheck * 0.25
                 checkingAccount = paycheck * 0.50
                 print("my payceck for working " + str(hours) + " hours is $" + str(paycheck))
                 print("Checking Account: $" + str(checkingAccount))
                 print("Retirement Account: $" + str(retirmentAccount))
                 print("Saving Account: $" + str(savingAccount))
                 






















# Run the following ccode in your temial 
# Once you've comfimed the code works, make the following code adjustments

# * Note: you may need to create new parameters, arguments 
# - Do not replace tje exisiting c0de. you are to create new additional code 

# 1. Sruge prcing - If surge pricing true, the basse fare is increased by .75
# * Hint: create a new surrgePrice parameter 

# 2. Ride Discount - if rhe user has a discount, reduce the total ride 


#3. Long distance rate - if the miles exced 10, the cost 
# per mile increase to 3.50 


def rideShareCalulator(miles):
    base_fare = 3.00
    cost_per_mile = 2.00

    if miles > 10:
        cost_per_mile = 3.50 
        

    print('The final price for this ride is $' + str(base_fare + (miles * cost_per_mile)))
rideShareCalulator(2)

  
