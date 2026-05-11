# client.py
#This project was made by Abdulrahman Ali, Muhammad Waleed, Ansari
#1. Write import statements here
import socket
import sys
import xml.etree.ElementTree as ET


#2. Write code here to estalish connection with the server

if len(sys.argv) != 2:
    print("Usage: python3 client.py <xml_file>")
    sys.exit(1)

xml_file = sys.argv[1]



#3. Write code to get the XML file from the command-line argument 

with open(xml_file, "r") as f:
    xml_data = f.read()

print("\n[CLIENT] Original XML:")
print(xml_data)



#4. Write code to send the XML file to the server 

# Parse XML and merge args
root = ET.fromstring(xml_data)
method = root.find("method").text

args = [arg.text.strip() for arg in root.findall("arg")]
merged_args = " ".join(args)
 
final_xml = f"<envelope><method>{method}</method><arg>{merged_args}</arg></envelope>"
print("\n[CLIENT] XML sent to server:")
print(final_xml)

HOST = "192.168.56.10"   
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

client_socket.sendall(final_xml.encode())




#5. Write code to receive the response XML file from the server, 
# and print the result to the screen 
response = client_socket.recv(4096).decode()

print("\n[CLIENT] Response from server:")
print(response)

root = ET.fromstring(response)
result = root.find("result").text

print("\n==============================")
print(f"Result: {result}")
print("==============================")


#6. Write code to close the connection
 
client_socket.close()

    