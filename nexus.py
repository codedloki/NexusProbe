import argparse
import os
import platform
import re
import socket
import subprocess


class Scannner:
    def __init__(
        self,
        file,
        ip,
        port,
        verbose=False,
    ):
        self.file = file
        self.verbose = verbose
        self.ip = ip
        self.port = 8000
        self.targets = []
        self.live_hosts = []
        print("Scan Started")
        #
        #

    def scan_port(self):
        print(f"IP received {self.ip} : {self.port}")
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(2)
            result = s.connect_ex((self.ip, self.port))
            # print(f" [+] Result  : {result} ")
            if result == 0:
                print(f"[+] Port {self.port} is Open")
            else:
                print(f"[+] Port {self.port} is Closed")
        except Exception as e:
            print(f"Error Occured : {e}")

    def is_alive(self, target):
        """
        Check if host is online
        """
        try:
            print(f"Received IP : {target}")
            param = "-n" if platform.system().lower() == "windows" else "-c"
            command = ["ping", param, "1", target]
            print(f"Running command : {command}")
            return (
                subprocess.call(
                    command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                )
                == 0
            )
        except Exception as e:
            print(f"Error Occured : {e} ")

    # read content from file
    def read_file(self):
        print(f"Staring to read from {self.file}")
        with open(f"{self.file}", "r") as f:
            ext_data = f.read()
            print(ext_data)
            ip_pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
            ext_ips = re.findall(ip_pattern, ext_data)
            print(ext_ips)
            # print("E:", ext_ips)

            print("Extracted Ips : ", list(ext_ips))
            # self.targets.append(list(ext_ips))
            self.targets = list(ext_ips)
            # print(f"Ip 1 : {list(ext_ips)[0]} ")
            for target in self.targets:
                if self.verbose:
                    print(f"Pinging   {target} ...")
                self.live_hosts.append(target) if self.is_alive(target) else print(
                    f"Target {target} is offline"
                )
            with open("live_host.txt", "w") as f:
                for ip in self.live_hosts:
                    f.write(ip)
                f.close()

            # print("Alive Status", self.is_alive(list(ext_ips)[1]))
        if self.verbose:
            print(f"Targets Online  : {self.live_hosts}")

    # Start the scan
    def run(self):
        if self.verbose:
            print("")
            print(f"[+] Running Scan with file : {self.file}")
            self.read_file()
        else:
            print(self.file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Nexus Probe")
    parser.add_argument("-f", "--file", required=True, help="Input File of Targets")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose Ouptut")
    parser.add_argument("-ip", "--ipaddress", required=False, help="Ip Address")
    parser.add_argument("-p", "--port", required=False, help="Port")

    args = parser.parse_args()
    app = Scannner(args.file, args.ipaddress, args.port, args.verbose)
    app.run()
