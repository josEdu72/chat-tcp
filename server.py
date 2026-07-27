import socket

HOST = "127.0.0.1" 
PORTA = 5001

servidor=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()
print(f"Servidor aguardando conexão em {HOST}:{PORTA}")

conexao,endereco=servidor.accept()

print (f"Cliente conectado:{endereco}")

dados = conexao.recv(1024)
mensagem = dados.decode("utf-8")

print(f"Mensagem recebida:{mensagem}")

conexao.close()
servidor.close()