import socket
from product import Product
import pickle

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.connect((socket.gethostname(),4571))

    while True:
        msg=s.recv(1024)

        if not msg:
            print("No message form the server. Closing the connection...")
            break
        #print("Message from the server:",msg.decode("utf-8"))  #str byte

        print("Type of received message:",type(msg))
        print("Message data:",msg)
        unpickled_data=pickle.loads(msg)

        print("Type of deserialized message:",type(unpickled_data))
        print("Deserialized data:",unpickled_data)

        if isinstance(unpickled_data,Product):
            print(unpickled_data.pid)
            print(unpickled_data.pname)
            print(unpickled_data.pprice)