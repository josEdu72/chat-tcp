import socket

HOST = "127.0.0.1"
PORTA = 5001

cliente = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

cliente.connect((HOST, PORTA))

print(f"Conectado ao servidor em {HOST}:{PORTA}")
print("Digite /sair para encerrar a conversa.")

while True:
    mensagem = input("Você: ")
    cliente.sendall(mensagem.encode("utf-8"))
    if mensagem.lower() == "/sair":
        print ("Você encerrou a conversa.")
        break
    dados = cliente.recv(1024)
    if not dados:
        print("O servidor encerrou a conexão")
        break
    resposta = dados.decode("utf-8")
    print (f"Servidor:{resposta}")
    if resposta.lower() == "/sair":
        print ("O servidor encerrou a conversa.")
        break
    

cliente.close()
print("Cliente encerrado") 