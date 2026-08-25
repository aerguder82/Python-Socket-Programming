import socket
from product import Product
import pickle
import time

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((socket.gethostname(),4571))

    python_dict={"a":1,"b":2}
    custom_objects=[Product("P024","Torch",13),
                    Product("P025", "Waterbottle", 5),
                    Product("P026", "Keyboard", 20),
                    Product("P027", "mouse", 8),
                    Product("P028", "Ubscable", 2) ]


    pickled_dict=pickle.dumps(python_dict)
    print("Seriailized dictionary type:",type(pickled_dict))



    s.listen(5)
    print("Server is up. Listening for connections...\n")

    client,address=s.accept()

    print("connection to", address,"established\n")
    print("client object:",client,"\n")

    #client.send(bytes(str(python_dict),"utf-8"))
    #client.send(bytes(str(custom_object),"utf-8"))

    client.send(pickled_dict)

    for custom_object in custom_objects:
        pickled_object = pickle.dumps(custom_object)
        print("Serialized object type:", type(pickled_object))
        client.send(pickled_object)
        print("sent object:",custom_object.pid)
        time.sleep(2)

