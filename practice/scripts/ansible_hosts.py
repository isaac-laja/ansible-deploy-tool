import subprocess
import json

def scan_host_file():
    inventory_list = subprocess.run(["ansible-inventory", "--list"], capture_output=True, text=True)
    hosts_list = json.loads(inventory_list.stdout)
    print("Hosts in inventory:")
    for i in hosts_list:
        if i == "_meta": 
            continue
        else: 
            print(i)
    hosts_choice = input("Which hosts would you like to use? (comma separated): ")
    return hosts_choice.split(",")


def add_hosts(file_path):
    ansible_hosts = []
    print("Please enter the new host information.")
    ansible_num_hosts = input("Number of Hosts: ")
    for i in range(int(ansible_num_hosts)):
        host = input(f"Ansible Host {i + 1}: ")
        ansible_hosts.append(host)
        i = i + 1
    ansible_user = input("Ansible User: ")
    ansible_password = input("Ansible Password: ")  
    print("Adding hosts to inventory...")
    with open(rf"{file_path}", "a") as f: 
        f.write("\n\n[linux]")
        for i in ansible_hosts: 
            f.write(f"\n{i}")
        f.write(f"\n\n[linux:vars]\nansible_user={ansible_user}\nansible_password={ansible_password}")
    test_connection = input("Would you like to test the connection to the hosts? (y/n): ")
    if test_connection == "y": 
        connection = subprocess.run(["ansible", "linux", "-m", "ping"], capture_output=True, text=True)
        if connection.returncode == 0: 
            print("Sucess, able to ping hosts") 
        else: 
            print(f"Error, unable to ping hosts\n{connection.stdout}")
