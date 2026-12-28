# key value pairs, dictnary is mutable, duplicate keys are not allowed, values can be of any data type

info = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

print (info)
print(info["name"])

# get all keys
print(info.keys())

# update value
info["age"] = 31
print(info)

# add new key value pair
info["country"] = "USA"
print(info)