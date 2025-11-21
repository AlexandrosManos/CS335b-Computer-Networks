import socket
import sys
import re
import os

assert (len(sys.argv) == 1)

TCP_PORT = 50000

# Taking the IP of this server and storing it in TCP_IP.
pipe = os.popen("ifconfig")
ifconf_out = pipe.read()
index = ifconf_out.find('8')
TCP_IP = ifconf_out[index:(index + 10)]

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP socket.
sock.bind((TCP_IP, TCP_PORT))  # Bind socket to IP and port.
sock.listen(1)  # Listen for incoming connections.


conn, addr = sock.accept()  # Accept connection from client.
print('Connection established with', addr[0])


IP_str = conn.recv(150).decode('ascii')

IP_list = IP_str.split('\n')
IP_list = [ip for ip in IP_list if ip]  # Remove empty strings.

print("Received " + IP_str.strip().replace('\n', ',  ') + " from host " + addr[0] + " on port " + str(addr[1]) + " over TCP.")


OUT_msg = ""
# Ping and Traceroute for each IP
for ip in IP_list:
    if ip != TCP_IP:
        # print('\n')
        ping_pipe = os.popen("ping -c 3 " + ip)
        ping_out = ping_pipe.read()
        output = ping_out.split()
        avg_rtt = output[-2].split('/')
        # print("Latency: ", avg_rtt[1])
        OUT_msg += avg_rtt[1] + "\n"

        trace_pipe = os.popen("traceroute " + ip)
        trace_out = trace_pipe.read()
        hops = trace_out.count('\n') - 1
        # print('Number of HOPS: ', hops)
        path = re.findall(r'\(.*?\)', trace_out)
        path = [s.strip('() ') for s in path]
        path = path[1:]  # Remove first local router (this host)
        OUT_msg += ",".join(path) + "\n" + str(hops) + "\n"
        # print("Traceroute path: ", path, '\n')

conn.send(OUT_msg.encode())

sock.close()
conn.close()