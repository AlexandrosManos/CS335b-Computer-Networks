import socket
import subprocess

def handle_connection(client_socket):
    while True:
        try:
            target_ip = client_socket.recv(1024).decode()
            if not target_ip:
                break

            # Ping: Get average latency
            ping_proc = subprocess.Popen(['ping', '-c', '4', target_ip], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            ping_output, _ = ping_proc.communicate()
            latency = "N/A"
            for line in ping_output.decode().split('\n'):
                if "rtt min/avg/max" in line or "round-trip min/avg/max" in line:
                    latency = line.split('=')[1].split('/')[1].strip() + ' ms'

            # Traceroute: Get hop IPs
            traceroute_proc = subprocess.Popen(['traceroute', '-n', target_ip], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            traceroute_output, _ = traceroute_proc.communicate()
            hops = []
            for line in traceroute_output.decode().split('\n')[1:]:
                if line:
                    parts = line.split()
                    if len(parts) > 1:
                        hops.append(parts[1])
            hop_count = len(hops)

            result = f"latency:{latency};hops:{hop_count};path:{'->'.join(hops)}"
            client_socket.sendall(result.encode())
        except Exception as e:
            print(f"Error during handling request: {e}")
            break

    client_socket.close()


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("0.0.0.0", 2008))
    server_socket.listen(5)
    print("Server is listening on port 2008...")

    while True:
        client_sock, addr = server_socket.accept()
        print(f"Accepted connection from {addr}")
        handle_connection(client_sock)

if __name__ == "__main__":
    main()