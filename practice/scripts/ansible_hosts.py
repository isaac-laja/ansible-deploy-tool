import subprocess

def scan_host_file():
    inventory_list = subprocess.run(["ansible-inventory", "--list"], capture_output=True, text=True)
    return inventory_list


def add_hosts(ansible_hosts, ansible_user, ansible_password):
    print("Adding hosts to inventory...")
    with open(r"C:\Users\isaac\Documents\Ansible Tool/hosts.ini", "a") as f: 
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
