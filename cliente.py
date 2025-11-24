import socket


'''Configurações do Cliente, repete a configuração do servidor'''
HOST = '127.0.0.1' # O IP do servidor
PORT = 65432       

def iniciar_cliente():
    # Cria o socket do cliente
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT)) # Tenta conectar ao servidor
            print("Conectado ao CineBot! (Digite 'sair' para encerrar)")
            print("-" * 40)
        except ConnectionRefusedError:
            print("Não foi possível conectar. Verifique se o servidor está ligado.")
            return

        while True:
            msg = input("Você: ")
            
            # Envia a mensagem codificada em bytes
            s.sendall(msg.encode('utf-8'))
            
            # Recebe a resposta do servidor
            data = s.recv(1024)
            resposta = data.decode('utf-8')
            
            print(f"Bot: {resposta}")
            print("-" * 40)

            if msg.lower() == 'sair':
                break

if __name__ == "__main__":
    iniciar_cliente()