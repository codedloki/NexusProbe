import argparse
import os
import re


class Scannner:
    def __init__(self, file, verbose=False):
        self.file = file
        self.verbose = verbose
        # print("Scan Started")

    # data cleaning

    # read content from file
    def read_file(self):
        print(f"Staring to read from {self.file}")
        with open(f"{self.file}", "r") as f:
            ext_data = f.read()
            print(ext_data)
            ip_pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
            ext_ips = re.findall(ip_pattern, ext_data)
            # print("E:", ext_ips)
            print("Extracted Ips : ", list(ext_ips))
        print(f"Finished Reading {self.file}")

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

    args = parser.parse_args()
    app = Scannner(args.file, args.verbose)
    app.run()
