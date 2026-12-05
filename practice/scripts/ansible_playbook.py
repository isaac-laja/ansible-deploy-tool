from task_create_user import create_user

def playbook(choices): 
    playbook_vars = {}
    file_name = input("File name: ")
    file_path = fr"C:\Users\isaac\Documents\Ansible Tool/{file_name}.yml"
    playbook_name = input("Playbook Name: ")
    playbook_become = input(("Become (true/false): ").lower())
    playbook_hosts = input("Hosts: ")
    num_vars = int(input("Number of variables: "))
    for i in range(num_vars): 
        var = input("Variable name: ")
        var_value = input("Variable value: ")
        confirmation = input("Is the correct (y/n): ")
        while confirmation != "y": 
            var = input("Variable name: ")
            var_value = input("Variable value: ")
            confirmation = input("Is the correct (y/n): ")
        playbook_vars[f"{var}{i}"] = var_value
    with open(file_path, "w") as f: 
        f.write("---")
        f.write(f"\n- name: {playbook_name}")
        f.write(f"\n  become: {playbook_become}")
        f.write(f"\n  hosts: {playbook_hosts}")
        f.write("\n  vars:")
        for var in playbook_vars: 
            value = playbook_vars.get(i)
            f.write(f"\n   {var}: {value}")
        f.write("\n  tasks:")
    if "1" in choices:
        create_user(file_path)
    if "2" in choices:
        configure_timezone()
    if "3" in choices:
        update_system_packages()
    if "4" in choices:
        configure_firewall_rules()
    if "5" in choices:
        join_domain()
    if "6" in choices:
        configure_network_printers()
    if "7" in choices:
        configure_network_settings()
    if "8" in choices:
        configure_storage_and_mounts()
    if "9" in choices:
        deploy_security_agents()
    if "10" in choices:
        apply_automation_configs()
    if "11" in choices:
        custom_task()


def configure_timezone():
    task_name = input("Task name: ")
    module = "ansible.builtin.timezone"
    timezone = input("Timezone: ")
    print(task_name, module, timezone)

def update_system_packages():
    task_name = input("Task name: ")
    module = "ansible.builtin.package"
    package_name = input("Package name: ")
    state = input("State (present/absent): ")
    print(task_name, module, package_name, state)

def configure_firewall_rules(): 
    print("Configuring firewall rules...")

def join_domain():
    print("Joining domain...")

def configure_network_printers(): 
    print("Configuring network printers...")

def configure_network_settings():
    print("Configuring network settings...")

def configure_storage_and_mounts():
    print("Configuring storage and mounts...")

def deploy_security_agents():
    print("Deploying security agents...")

def apply_automation_configs():
    print("Applying automation configs...")

def custom_task():
    print("Executing custom task...")