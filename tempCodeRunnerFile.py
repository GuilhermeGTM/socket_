
# Recebendo informação do servidor
confirmacao = sock.recv(1024)
if confirmacao == b"ok":
    print('Mensagem recebida')