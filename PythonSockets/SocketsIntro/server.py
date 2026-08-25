import socket

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((socket.gethostname(),4571))

    try:
        s.settimeout(10)
        s.listen(5)

        print("Server is up. Listening for connections...")

        client,address=s.accept()
        print("connection to",address,"established\n")
        print("Client object:",client,"\n")
        client.send(bytes("Hello Welcome to Socket Programming","utf-8"))
    except socket.timeout:
        print("The timeout has been exceeded. Closing the connection...")