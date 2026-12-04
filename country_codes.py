country_code = {'India': '0091',
                'Australia':'0075',
                'Nepal': '00977'}
print("Country code for india ")
print(country_code.get('India', 'Not found'))

print("country code for japan -")
print(country_code.get('Japan', 'not found'))