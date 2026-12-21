contact_info={
    "Alice": "55-1234",
    "Bob": "44-3847"
}

alice_phone = contact_info["Alice"]
print(alice_phone)

contact_info["Alice"] = "66-3748"
print(contact_info)

contact_info["Eve"]= "77-5968"
print(contact_info)

del contact_info["Bob"]
print(contact_info)

keys = contact_info.keys()
print(keys)

values = contact_info.values()
print(values)

items = contact_info.items()
print(items)

contact_information = {
    "Alice" : {
        "phone_number": "55-4495"
        "email": "alice@gmail.com"
        "adress": "123 Main Street"
        "birthday": "09/11/2009"
    }
    "Bob" : {
        "phone_number": "55-4494"
        "email": "bob@gmail.com"
        "adress": "124 Main Street"
        "birthday": "08/10/2009"
    }
    "Eve" : {
        "phone_number": "55-4491"
        "email": "eve@gmail.com"
        "adress": "129 Main Street"
        "birthday": "09/11/2008"
    }
}