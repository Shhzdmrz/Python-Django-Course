import requests

url = "https://api.github.com/users/"
r = requests.get(url + "shhzdmrz")

print(r.status_code)       # 200
try:
    data = r.json()
except Exception as e:
    print("Unable to parse data to json", e)
finally:
    print("Api responded")

print(data["name"])
print(data["public_repos"])

#  2.34.2


try{
    //statment
 if(value is null)
 new Exception("Value is null")
 raise Exception("value is null")
}
catch(Exception ex){

}





