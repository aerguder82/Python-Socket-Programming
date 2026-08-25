import socket



with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.connect((socket.gethostname(),4571))

    msg=s.recv(1024)   #1024 byte
    print("Message from:",msg.decode('utf-8'))



