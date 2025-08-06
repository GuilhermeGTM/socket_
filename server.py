import socket

HOST = 'localhost'
PORT = 8002

# PROTOCOLO TCP/IP
# AF_INET Define o tipo de endereço: IPv4 (ex: 192.168.0.1)
# SOCK_STREAM Define o tipo de conexão: TCP (confiável, orientada à conexão).
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Define o host e a porta
sock.bind((HOST, PORT))

# Define o limite de acessos
sock.listen(5)

while True:
    novoSock, _ = sock.accept()

     
    # MANDANDO IMAGEM
    nomeArquivo = novoSock.recv(1024).decode()
    novoArquivo = novoSock.recv(1000000000)

    with open(f'arquivos/{nomeArquivo}.png', 'wb') as arq:
        arq.write(novoArquivo)
    

    """
    # MANDANDO MENSAGEM
    mensagem = novoSock.recv(1024).decode() # recebe um dado e define o tamanho, decode muda de binario para str
    print(mensagem)
    """

    novoSock.send(b"ok") # envia a mensagem para quem se conectou


    