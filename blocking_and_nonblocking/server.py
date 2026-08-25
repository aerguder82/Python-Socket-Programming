from datetime import datetime
import socket


with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((socket.gethostname(),4571))
    s.listen(5)

    print("server is up.Listening to connection...")

    client,address=s.accept()
    print("connection to",address,"established\n")
    print("client object:",client,"\n")

    start_time=datetime.now()

    data=client.recv(1024)
    total_received_size=len(data)

    i=1

    while data:
        print(data.decode("utf-8"))
        data=client.recv(1024)
        total_received_size+=len(data)
        i+=1
    print("All data received in %i batches" %i)
    client.close()

end_time=datetime.now()
print("duration:",end_time-start_time)
print("size of data received: %i bytes" %total_received_size)