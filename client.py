import socket

HOST = "127.0.0.1"
PORTA = 5001

cliente = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

cliente.connect((HOST, PORTA))

print(f"Conectado ao servidor em {HOST}:{PORTA}")

mensagem = "Olá, servidor!"
cliente.sendall(mensagem.encode("utf-8"))

cliente.close()