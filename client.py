import socket
import threading


HOST = "127.0.0.1"
PORTA = 5001

cliente = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

def receber_mensagens():
    while True:
        try:
            dados = cliente.recv(1024)

            if not dados:
                print("\nO servidor encerrou a conexão.")
                break
            mensagem = dados.decode("utf-8")
            print (f"\n{mensagem}")
            print ("Você: ", end="", flush=True)
            
        except (ConnectionResetError, OSError):
            break

try:
    cliente.connect((HOST, PORTA))

    pedido = cliente.recv(1024).decode("utf-8")
    if pedido == "NOME":
        nome = input("Digite seu nome:").strip()
        if not nome:
            nome = "Anônimo"
        cliente.sendall(nome.encode("utf-8"))
    boas_vindas = cliente.recv(1024).decode("utf-8")

    print(f"Conectado ao servidor em {HOST}:{PORTA}")
    print("Digite /sair para encerrar.")
    print (f"\n{boas_vindas}")

    thread_recebimento = threading.Thread(
        target=receber_mensagens,
        daemon=True
    )
    thread_recebimento.start()

    while True:
        mensagem = input("Você: ")
        cliente.sendall(mensagem.encode("utf-8"))

        if mensagem.lower() == "/sair":
            break
except ConnectionRefusedError:
    print("Não foi possível conectar. O servidor está ligado?")
except OSError:
    print("A conexão com o servidor foi interrompida.")  
finally:
    try:
        cliente.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass  
    cliente.close()
    print("Cliente encerrado.") 