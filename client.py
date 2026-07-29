import socket

HOST = "127.0.0.1"
PORTA = 5001

cliente = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

try:
    cliente.connect((HOST, PORTA))

    print(f"Conectado ao servidor em {HOST}:{PORTA}")
    print("Digite /sair para encerrar.")

    while True:
        mensagem = input("Você: ")
        cliente.sendall(mensagem.encode("utf-8"))
        dados = cliente.recv(1024)
        if not dados:
            print("O servidor encerrou a conexão")
            break
        resposta = dados.decode("utf-8")
        print (resposta)
        if mensagem.lower() == "/sair":
            break
except ConnectionRefusedError:
    print("Não foi possível conectar. O servidor está ligado?")
except ConnectionResetError:
    print("A conexão com o servidor foi interrompida.")  
finally:  
    cliente.close()
    print("Cliente encerrado") 