import json

json_str = '{"name": "Rohan", "isTeacher": true}'

py_obj = json.loads(json_str)

print(py_obj)

py_obj = {
    "name": "John Doe",
    "isTeacher": True,
}

json_str = json.dumps(py_obj)

print(json_str)

# with file 
with open("data.json", "w") as f:
    json.dump(py_obj, f, indent=4, sort_keys=True)