from ansible_hosts import scan_host_file, add_hosts 
from ansible_playbook import playbook
import subprocess

num = 0
choices_list = []
ansible_install = None

print("Welcome to the Ansible Deployment Tool. Please enter the following information to get started. Please note that this tool is designed to work with Ansible and requires Ansible to be installed on your system.")
ansible_verify = subprocess.run(["which", "ansible"], capture_output=True, text=True)
print(ansible_verify.stdout)
if ansible_verify.returncode != 0:
    print("Ansible is not installed on this system. Please install Ansible and try again.")
    install_ansible = input("Would you like to install Ansible now? (y/n): ")
    if install_ansible == "y":
        ansible_install = subprocess.run(["sudo -n apt install ansible -y"], shell=True, capture_output=True, text=True)
    else: 
        print("Ansible is required to use this tool. Exiting...")
        exit()

ansible_dump = subprocess.run(["ansible-config", "dump"], capture_output=True, text=True)
ansible_dump = ansible_dump.stdout.splitlines("\n")
for line in ansible_dump:
    if "DEFAULT_HOST_LIST" in line: 
        hosts_file = line.split("=")[1]
        print(f"Ansible Hosts File: {hosts_file}")
        hosts_file = hosts_file.split("[]")
        if "," in hosts_file:
            hosts_file = hosts_file.split(",")
    elif "CONFIG_FILE" in line: 
        config_file = line.split("=")[1]
        print(f"Ansible Config File: {config_file}")
user_choice = input("What would you like to do? \n(1) Create a new playbook\n(2) Use an existing playbook\n(3) Add new hosts \n(4) Edit existing playbook\n(5) Exit: ")
if user_choice == "1":
    scan_hosts = input("Would you like to use existing host groups? (y/n): ")
    if scan_hosts == "y":
        hosts_choice = scan_host_file()
    else:  
        add_hosts(hosts_file)
    num_plays = input("Number of Plays: ")

    print(num_plays)
    num_plays = int(num_plays)

    available_tasks = [
        "1. Create User Account",
        "2. Configure Timezone",
        "3. Update System Packages",
        "4. Configure Firewall Rules",
        "5. Join Domain",
        "6. Configure Network Printers",
        "7. Configure Network Settings",
        "8. Configure Storage & Mounts",
        "9. Deploy Security Agents",
        "10. Apply Automation Configs",
        "11. Custom"
    ]

    while num < num_plays: 
        playbook_choices = input(f"Select Task: \n Options:\n  {"\n  ".join(available_tasks)}\n")
        choices_list.append(playbook_choices)
        if len(choices_list) == num_plays:
            playbook(choices_list, hosts_choice)
if user_choice == "3":
    add_hosts(hosts_file)