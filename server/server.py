# server.py
#Thsi project was made by Abdalrahman Ali, Muhammad Waleed, Abdulrahman Ansari
#1. Write import statements here
import socket
import subprocess
import xml.etree.ElementTree as ET

HOST = "0.0.0.0"    
PORT = 5000


#2. write code here to estalish connection with the client

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"[SERVER] listening on port {PORT}...")


#3. Write code here to start an infinite loop
while True:
    conn, addr = server_socket.accept()
    print(f"\n[SERVER] connected with client: {addr}")

#4. write code here to accept client connect and receive XML file
    data = conn.recv(4096).decode()
    print("[SERVER] received XML:")
    print(data)

#5. Write code here to parse XML file
# then execute the proper method to get the result
# remember that you have three possible methods: square, sum, and gcd 

    root = ET.fromstring(data)
    method = root.find("method").text
    args = root.find("arg").text.strip().split()
    if method == "square":
        cmd = ["./square.sh", args[0]]

    elif method == "sum":
        cmd = ["./sum.sh"] + args

    elif method == "gcd":
        cmd = ["./gcd.sh"] + args

    else:
        response = "<envelope><result>ERROR: Invalid method</result></envelope>"
        conn.sendall(response.encode())
        conn.close()
        continue


#6. Write code here to wrap the result in an XML message and send it the client

    result = subprocess.check_output(cmd).decode().strip()

    response_xml = f"<envelope><result>{result}</result></envelope>"

    print("[SERVER] Sending response:")
    print(response_xml)

    conn.sendall(response_xml.encode())
    conn.close()
