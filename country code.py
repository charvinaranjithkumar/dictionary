country_codes = {'India': '0091', 'Australia': '0025', 'Nepal': '00977'}
country = input("Enter country name: ")
code = country_codes.get(country)
if code:
    print("The country is found. Its code is:", code)
else:
    print("The country is not found!")
