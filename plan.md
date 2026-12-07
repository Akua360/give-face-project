PSEUDOCODE


Ask for amount.
amount should not be less than or equal to 0 
if amount imputed is less than or equal to 0, display invalid amount and ask for amount to be imputed again
if amount imputed is not less than or equal to 0 then ask which network
network should be MTN, Telecel or AirtelTigo
if network imputed is not the same as these then display invalid network and ask user to enter a valid network
if a correct network is imputed then go ahead and ask for recipient's mobile number
ask user to confirm recipient's number again
if both numbers do not match then show" the numbers do not match. please try again"
if numbers match then ask for comfirmation of transaction
if confirmation is yes then display "Transfer confirmed. congratulations on successfully trans
fering amount to the number" 
if confirmation is no then display " transfer cancelled. error transfer not confirmed."
for transfer charges, MTN and Telecel have the same tranfer charges
so, if amount is less than or equal to 100 transfer charges for both MTN and Telecel is equal to the amount multiplied by 0.03
if amount is less than or equal to 1000 then transfer charges for both MTN and Telecel is equal to amount multiplied by 0.05
if amount is less than 100 then transfer charges should be amount multiplied by 0.02
but if amount is less than or equal to 100 and the network chosen was AirtelTigo then transfer charges should be amount multiplied by 0.02
and if amount is less than or equal to 1000 and the network is still AirtelTigo then transfer charges will be equal to amount multiplied by 0.04
if amount is less than 100 on AirtelTigo then transfer charges should be equal to amount multiplied by 0.01
