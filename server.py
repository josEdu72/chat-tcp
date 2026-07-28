import socket

HOST = "127.0.0.1" 
PORTA = 5001

servidor=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()
print(f"Servidor aguardando conexão em {HOST}:{PORTA}")

conexao,endereco=servidor.accept()

print (f"Cliente conectado:{endereco}")
print ("Digite /sair para encerrar a conversa.")

while True:
    dados = conexao.recv(1024)

    if not dados:
        print ("O cliente encerrou a conexão")
        break

    mensagem = dados.decode("utf-8")
    print (f"Cliente:{mensagem}")
    if mensagem.lower()=="/sair":
        print ("Conversa encerrada pelo cliente.")
        break
    resposta = input ("Servidor: ")
    conexao.sendall(resposta.encode("utf-8"))
    if resposta.lower() == "/sair":
        print ("Conversa encerrada pelo servidor.")
        break
 


conexao.close()
servidor.close()

print ("Servidor encerrado.")