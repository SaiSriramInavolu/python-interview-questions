import requests

url = "https://jsonplaceholder.typicode.com/users"
def create_user(name,email):
    data = {"name":f"{name}", "email":f"{email}"}
    response = requests.post(url,json=data)
    return {"status":response.status_code,"content":response.json()}
def get_users(user_id):
    response = requests.get(f"{url}/{user_id}")
    return {"status" : response.status_code,"content":response.json()}
def update_user(user_id):
    data = {"name":"rajesh", "email":"rajesh12@gmail.com"}
    response = requests.put(f"{url}/{user_id}",json=data)
    return {"status":response.status_code,"content":response.json()}
def patch_update(user_id):
    data = {"email":"rajesh245@gmail.com"}
    response = requests.patch(f"{url}/{user_id}",json=data)
    return {"status":response.status_code,"content":response.json()}
def delete_user(user_id):
    response = requests.delete(f"{url}/{user_id}")
    return {"status":response.status_code,"content":response.json()}

print(create_user("sriram","saisriram@gmail.com"))
