import requests
data = {"prompt":"ali isand pakistan and india and 03182828282 FA24-BCS-083"}
response = requests.post('http://127.0.0.1:5000/process',json = data)
print(response.json())

