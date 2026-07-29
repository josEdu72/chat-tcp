import socket
import threading

HOST = "127.0.0.1" 
PORTA = 5001

def atender_cliente (conexao, endereco):
    print(f"Cliente conectado:{endereco}")

    try:
        while True:
            dados = conexao.recv(1024)

            if not dados:
                print(f"Cliente {endereco} fechou a conexao")
                break

            mensagem = dados.decode("utf-8")   

            print (f"[{endereco}] {mensagem}")

            if mensagem.lower() == "/sair":
                conexao.sendall(
                    "Você foi desconectado do servidor.".encode("utf-8")
                )
                break
            resposta = f"Servidor recebeu: {mensagem}"
            conexao.sendall(resposta.encode("utf-8"))

    except ConnectionResetError:
        print (f"Cliente {endereco} desconectou inesperadamente.")
    finally:
        conexao.close()
        print (f"Conexao encerrada: {endereco}")      

servidor=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()
servidor.settimeout(1.0)

print (f"Servidor multicliente ativo em {HOST} : {PORTA}")
print ("Pressione Ctrl + C para encerrar o servidor")

try:
    while True:
        try:
            conexao, endereco= servidor.accept()
        except socket.timeout:
            continue


        thread_cliente = threading.Thread(
            target=atender_cliente, 
            args=(conexao, endereco),
            daemon=True
         )
        thread_cliente.start()
        clientes_ativos = threading.active_count() - 1
        print (f"Clientes ativos:{clientes_ativos}")
except KeyboardInterrupt:
    print("\n Servidor sendo encerrado...")

finally:
    servidor.close()
    print("Servidor encerrado.")


        



