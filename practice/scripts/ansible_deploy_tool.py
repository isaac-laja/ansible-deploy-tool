from ansible_hosts import scan_host_file, add_hosts 
from ansible_playbook import playbook

num = 0
choices_list = []
ansible_hosts = []

print("Welcome to the Ansible Deployment Tool. Please enter the following information to get started. Please enter the ansible host, user, and password. Then enter the playbook name and the number of plays you would like to run. You will then be prompted to select the tasks you would like to run in the playbook.")
scan_hosts = input("Would you like to use existing host groups? (y/n): ")
if scan_hosts == "y":
    ansible_inventory = scan_host_file()
    print(ansible_inventory.stdout)
else: 
    print("Please enter the new host information.")
    ansible_num_hosts = input("Number of Hosts: ")
    for i in range(int(ansible_num_hosts)):
        host = input(f"Ansible Host {i + 1}: ")
        ansible_hosts.append(host)
        i = i + 1
    ansible_user = input("Ansible User: ")
    ansible_password = input("Ansible Password: ")  
    add_hosts(ansible_hosts, ansible_user, ansible_password)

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
        playbook(choices_list)