import os
import datetime
import platform
import subprocess

class PingMonitor:
    def __init__(self):
        self.hosts = []
        self.log_file = "ping_log.txt"

    def add_host(self, host):
        self.hosts.append(host)

    def remove_host(self, host):
        if host in self.hosts:
            self.hosts.remove(host)

    def start_monitoring(self):
        while True:
            for host in self.hosts:
                response = os.system("ping -c 1 " + host)
                if response == 0:
                    log_message = f"{datetime.datetime.now()} - {host} is up"
                else:
                    log_message = f"{datetime.datetime.now()} - {host} is down"
                self.log_message(log_message)
                print(log_message)

    def log_message(self, message):
        with open(self.log_file, "a") as file:
            file.write(message + "\n")

def main():
    monitor = PingMonitor()
    while True:
        print("1. Add host")
        print("2. Remove host")
        print("3. Start monitoring")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            host = input("Enter host IP or name: ")
            monitor.add_host(host)
        elif choice == "2":
            host = input("Enter host IP or name: ")
            monitor.remove_host(host)
        elif choice == "3":
            monitor.start_monitoring()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()