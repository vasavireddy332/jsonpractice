import requests
api_url = "http://localhost:3000/books"
data=requests.get(api_url).json()
print(data)

new_book = {
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "price": 500
}
res=requests.post(api_url, json=new_book)
print(res.json())