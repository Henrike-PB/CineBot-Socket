import socket

# Configurações do Servidor
HOST = '127.0.0.1'
PORT = 65432

'''Base de Conhecimento (Perguntas e Respostas)
   As chaves estão em minúsculas para facilitar a comparação
'''
banco_dados = {
    "oi": "Olá! Bem-vindo ao CineBot. Como posso ajudar?",
    "ola": "Olá! Bem-vindo ao CineBot. Como posso ajudar?",
    "filmes": "Hoje temos em cartaz: 1. Oppenheimer, 2. Barbie e 3. Homem-Aranha.",
    "preço": "O ingresso custa R$ 30,00 (inteira) e R$ 15,00 (meia).",
    "horario": "As sessões começam às 14h, 17h e 20h.",
    "sair": "Obrigado por utilizar o CineBot. Até logo!"
}

def iniciar_servidor():
    # Criação do socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT)) # Associa o socket ao endereço e porta
        s.listen()           # Coloca o socket em modo de escuta
        
        print(f"🤖 CineBot iniciado! Aguardando conexão em {HOST}:{PORT}...")
        
        # Aceita a conexão (bloqueia até que um cliente conecte)
        conn, addr = s.accept()
        
        with conn:
            print(f"Conectado por: {addr}")
            
            while True:
                # Recebendo os dados do cliente (máx 1024 bytes)
                data = conn.recv(1024)
                if not data:
                    break
                
                # Decodificando a mensagem recebida
                mensagem_cliente = data.decode('utf-8').strip().lower()
                print(f"Cliente perguntou: {mensagem_cliente}")

                # Lógica de Resposta Simples
                resposta = "Desculpe, não entendi. Pode perguntar sobre 'filmes', 'preço' ou 'horario'?"
                
                # Verifica se alguma palavra chave está na mensagem
                if mensagem_cliente == "sair":
                    resposta = banco_dados["sair"]
                    conn.sendall(resposta.encode('utf-8'))
                    break
                
                # Busca por palavras-chave no dicionário
                for chave in banco_dados:
                    if chave in mensagem_cliente:
                        resposta = banco_dados[chave]
                        break
                
                # Envia a resposta de volta ao cliente
                conn.sendall(resposta.encode('utf-8'))

if __name__ == "__main__":
    iniciar_servidor()