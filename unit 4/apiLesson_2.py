

# Function that let uus share data nack and forth over 
# the internet 


import http

from attr import s
import requests 
# modules --> is a object with methods and properties that 
# were a;ready writtem/prewritten for us 


data = requests.get("http://restcountries.com/v3.1all2fileds=name")
print(data.json())

print(data)
print(data.json())



# use the API  to get the data on 1 African country 
# 1 south American country, and 1 African country. you should have 3 
# varibles returing data fro each type pf country.


print(data.json())
african_country = requests.get("http://restcountries.com/v3.1/name/nigeria")
print(african_country.json())                                                                                                               
south_american_country = requests.get (" http://restcountries.com/v3.1/name/brazil")
print(south_american_country.json())
asian_country = requests.get("http://restcountries.com/v3.1/name/japan")
print(asian_country.json())

