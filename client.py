import socket

HOST = 'localhost'
PORT = 8002

arquivo = open('tris.png', 'rb')

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conexão
sock.connect((HOST, PORT))



# MANDANDO IMAGEM
sock.send(input('Digite o nome do arquivo: ').encode())
sock.send(arquivo.read())


"""
# MANDANDO MENSAGEM
# Enviando
sock.send(input('Digite sua mensagem: ').encode()) # encode muda para binario
"""


# Recebendo informação do servidor
confirmacao = sock.recv(1024)
if confirmacao == b"ok": # se a mensagem foi recebida do server for ok printa algo
    print('Mensagem Recebida do Server')

