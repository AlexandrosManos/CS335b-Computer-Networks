import socket
import sys


TCP_SERVER_PORT = 50000
CONFIG_FILE = "config.txt"


def parse_arguments():
    if len(sys.argv) < 2:
        print("Usage: python client.py [NAME1-host,NAME2-host,...,NAMEn-host]")
        sys.exit(1)
    raw_hosts = sys.argv[1].strip("[]")
    return raw_hosts.split(',')


def load_config(file_path):
    with open(file_path, 'r') as f:
        return f.readlines()


def resolve_ips(hosts_list, config_lines):
    # ip_list = []
    ip_str = ""
    for host in hosts_list:
        for line in config_lines:
            line_list = line.split(' ')
            if host == line_list[0]:
                ip_str += line_list[1]

    ip_list = ip_str.split('\n')
    ip_list.remove('')
    return ip_list, ip_str


def format_path(path_ips, config_lines):
    path_str = ''
    for hop_ip in path_ips:
        for line in config_lines:
            parts = line.split()
            if hop_ip in parts:
                path_str += parts[0].replace('-router', '') + '-'
                break
    return path_str.rstrip('-')


def contact_servers(ip_list, hosts_list, ip_str, config_lines):
    auxil_list = []
    print("{:<25}{:<12}{:<15}{}".format("Hosts", "Latency", "No of hops", "Path"))
    print("-" * 70)

    for i in range(len(ip_list)):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((ip_list[i], TCP_SERVER_PORT))
        sock.send(ip_str.encode())

        msg_list = sock.recv(1024).decode('ascii').split('\n')
        # msg_list = list(filter(None, msg_list))
        msg_list.remove('')
        index = 0

        for j in range(len(ip_list)):
            if i != j:
                host_pair = "{}-->{}".format(hosts_list[i].replace('-host', ''), hosts_list[j].replace('-host', ''))
                latency = msg_list[index]
                index += 1

                path = msg_list[index].split(',')
                path_str = format_path(path, config_lines)
                index += 1

                hops = msg_list[index]
                index += 1

                print("{:<25}{:<12}{:<15}{}-{}-{}".format(
                    host_pair,
                    latency + " ms",
                    hops,
                    hosts_list[i].replace('-host', ''),
                    path_str.replace('-host', ''),
                    hosts_list[j].replace('-host', '')
                ))

        sock.close()



def main():
    hosts_list = parse_arguments()
    config_lines = load_config(CONFIG_FILE)
    ip_list, ip_str = resolve_ips(hosts_list, config_lines)
    contact_servers(ip_list, hosts_list, ip_str, config_lines)


if __name__ == "__main__":
    main()


