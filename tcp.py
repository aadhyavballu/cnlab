
from socket import *

serverName = "127.0.0.1"
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverName, serverPort))

sentence = input("Enter file name: ")

clientSocket.send(sentence.encode())

filecontents = clientSocket.recv(1024).decode()

print("From Server:", filecontents)

clientSocket.close()




from socket import *

serverName = "127.0.0.1"
serverPort = 12000

serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind((serverName, serverPort))

serverSocket.listen(1)

print("The server is ready to receive")

while True:

    connectionSocket, addr = serverSocket.accept()

    sentence = connectionSocket.recv(1024).decode()

    file = open(sentence, "r")

    l = file.read(1024)

    connectionSocket.send(l.encode())

    file.close()

    connectionSocket.close()
