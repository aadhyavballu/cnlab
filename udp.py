
from socket import *

serverName = "127.0.0.1"
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)

sentence = input("Enter file name: ")

clientSocket.sendto(sentence.encode("utf-8"), (serverName, serverPort))

filecontents, serverAddress = clientSocket.recvfrom(2048)

print("From Server:", filecontents.decode("utf-8"))

clientSocket.close()




from socket import *

serverPort = 12000

serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(("127.0.0.1", serverPort))

print("The server is ready to receive")

while True:
    sentence, clientAddress = serverSocket.recvfrom(2048)

    filename = sentence.decode("utf-8")

    try:
        file = open(filename, "r")
        l = file.read(2048)

        serverSocket.sendto(l.encode("utf-8"), clientAddress)

        print("Sent back to client:", l)

        file.close()

    except FileNotFoundError:
        serverSocket.sendto(b"File not found", clientAddress)
