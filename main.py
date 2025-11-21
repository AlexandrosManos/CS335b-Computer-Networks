import socket
import sys
import time

file_path = "config.txt"

def translate_config():
    host_ip = {}
    ip_routername = {}
    with open(file_path, 'r') as f:
        for line in f:
            if not line.strip():
                continue
            strips = line.split()
            name = strips[0]
            ips = strips[1:]
            if name.endswith('-host'):
                name = name.replace('-host', '')
                host_ip[name] = ips[0]
            elif name.endswith('-router'):
                routername = name.replace('-router', '')
                ip_routername[routername] = ips[0:]
    return host_ip, ip_routername


def resolve_hosts(hostnames, name_to_ip):
    return [name_to_ip[host] for host in hostnames if host in name_to_ip]

def ip_to_name(ip_address, ip_routername):
    for router_name, ip_list in ip_routername.items():
        if ip_address in ip_list:
            return router_name.replace('-router', '')
    return None

def print_results(data, hosts_info, routers_info):
    print()
    print ('    Hosts                  Latency     Hops          Path')
    print()
    for line in data:
        path_names = []
        host1, host2, latency, hops, path = line.split(' ')
        host1_str = ip_to_name(host1, hosts_info, routers_info)
        host2_str = ip_to_name(host2, hosts_info, routers_info)
        path_split = path.split('-')
        for ip in path_split:
            path_names.append(ip_to_name(ip, hosts_info, routers_info))
        final_path = ' -> '.join(path_names)
        if (len(latency) > 5):
            spaces = '      '
        else:
            spaces = '       '
        print ('    ' + host1_str + '-' + host2_str + '    ' + latency + spaces + hops + '             ' + final_path)
    print()
    return

def main():
    if len(sys.argv) < 2:
        print("Usage: python client.py host1, host2, ... hostN")
        sys.exit(1)
    # sys.argv[1].strip('[').strip(']').split(',')
    # hostnames = sys.argv[1:]

    TCP_PORT = int(sys.argv[2])

    host_ip, ip_routername = translate_config()


    servers = []
    for name in hostnames:
        if name in host_ip.keys():
            servers.append(host_ip[name])




if __name__ == "__main__":
    main()

# print("====================================================================================================")
