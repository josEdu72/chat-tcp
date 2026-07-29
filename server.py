import socket
import threading

HOST = "127.0.0.1" 
PORTA = 5001

clientes = {}
clientes_lock = threading.Lock()

def enviar_para_todos(mensagem, excluir=None):
    dados = mensagem.encode("utf-8")

    with clientes_lock:
        destinos = list(clientes.keys())

    for cliente in destinos:
        if cliente is excluir:
            continue
        try:
            cliente.sendall(dados)
        except OSError:
            pass

def remover_cliente(conexao):
    with clientes_lock:
        nome = clientes.pop(conexao, None)
        total = len(clientes)

    try:
        conexao.close()
    except OSError:
        pass
    if nome:
        print(f"{nome} saiu. Clientes ativos:{total}")
        enviar_para_todos(f"[SISTEMA] {nome} saiu do chat.")


def atender_cliente (conexao, endereco):
    nome = None

    try:
        conexao.sendall ("NOME".encode("utf-8"))
        dados_nome = conexao.recv(1024)
        if not dados_nome:
            return
        nome = dados_nome.decode("utf-8").strip()
        if not nome:
            nome = "Anônimo"
        with clientes_lock:
            clientes[conexao] = nome
            total = len(clientes)
        print (f"{nome} conectado ao {endereco}")
        print (f"Clientes ativos:{total}")
        conexao.sendall(
            f"[SISTEMA] Bem vindo ao chat, {nome}!".encode("utf-8")
        )
        enviar_para_todos(
            f"[SISTEMA] {nome} entrou no chat.",
            excluir=conexao
        )
        while True:
            dados = conexao.recv(1024)

            if not dados:
                break

            mensagem = dados.decode("utf-8").strip()   

            if mensagem.lower() == "/sair":
                break
            if not mensagem:
                continue
            mensagem_completa = f"{nome}: {mensagem}"
            print (mensagem_completa)
            enviar_para_todos(
                mensagem_completa,
                excluir=conexao
            )

    except (ConnectionResetError, ConnectionAbortedError, OSError):
        print (f"Cliente {endereco} desconectou inesperadamente.")
    finally:
        remover_cliente(conexao)    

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

except KeyboardInterrupt:
    print("\n Servidor sendo encerrado...")

finally:
    servidor.close()
    with clientes_lock:
        conexoes = list(clientes.keys())
    for conexao in conexoes:
        try:
            conexao.close()
        except OSError:
            pass
    print("Servidor encerrado.")


        



