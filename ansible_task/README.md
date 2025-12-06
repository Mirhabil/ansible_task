# 🚀 Ansible Project: Dockerized Flask Application with MariaDB Backend

This project automates the deployment of a containerized Flask web application connected to a MariaDB database server on a remote Ubuntu target machine using Ansible Roles and Ansible Vault for security.

## Project Objectives Met

* **Ansible Roles:** Used `database` and `webapp` roles for structured task separation.
* **Ansible Vault:** Used to securely encrypt and manage database credentials.
* **Docker Integration:** Automated the building of a custom Flask Docker image and its deployment.
* **Networking:** Successfully configured Docker container networking to communicate with the host-installed MariaDB server.

---

## 📋 Prerequisites

### Controller Machine (Kali)

* Ansible installed (version 2.9+ recommended)
* Python 3 and `pip`
* Docker Python SDK (required for Ansible's `community.docker` module):
    ```bash
    pip install docker
    ```

### Target Machine (Ubuntu)

* SSH access enabled for the `ansible_user` (e.g., `ubuntu`).
* The `ansible_user` must have `sudo` privileges without requiring a password (or the playbook will prompt for the remote user's password).

---
### 💻 Repository Setup
Follow these steps to clone the project from GitLab and enter the working directory on your controller machine (Kali):

1.Clone the Repository: 
```
git clone 
        git@github.com:Mirhabil/ansible_task.git
```
2.Change Directory: Navigate into the cloned project folder to execute the playbooks.
```
cd ansible-task
```

## ⚙️ Project Setup and Execution

### 1. File Structure

The project follows the standard Ansible best practice structure:
```
. 
    |-- Dockerfile
    |-- README.md
    |-- ansible.cfg
    |-- flask_app
    |   `-- app.py
    |-- inventory
    |-- roles
    |   |-- database
    |   |   |-- README.md
    |   |   |-- defaults
    |   |   |   `-- main.yml
    |   |   |-- files
    |   |   |-- handlers
    |   |   |   `-- main.yml
    |   |   |-- meta
    |   |   |   `-- main.yml
    |   |   |-- tasks
    |   |   |   `-- main.yml
    |   |   |-- templates
    |   |   |-- tests
    |   |   |   |-- inventory
    |   |   |   `-- test.yml
    |   |   `-- vars
    |   |       `-- main.yml
    |   `-- webapp
    |       |-- README.md
    |       |-- defaults
    |       |   `-- main.yml
    |       |-- files
    |       |-- handlers
    |       |   `-- main.yml
    |       |-- meta
    |       |   `-- main.yml
    |       |-- tasks
    |       |   `-- main.yml
    |       |-- templates
    |       |-- tests
    |       |   |-- inventory
    |       |   `-- test.yml
    |       `-- vars
    |           `-- main.yml
    |-- site.yml
    `-- vault.yml

```
### 2. Configure the Inventory

Edit the `inventory` file to point to your target Ubuntu VM:

```ini
# inventory
[ubuntu]
192.168.248.135 ansible_user=ubuntu  # <-- CHANGE IP ADDRESS TO YOUR TARGET VM'S IP
```
### 3. Review Vault Credentials
The following sensitive data is secured within vault.yml:
```
Variable,Description
db_user,User for the Flask application to connect as (flaskuser)
db_pass,Secure password for the application user (password)
db_name,Database name (flaskdb)
```
NOTE FOR INSTRUCTOR: The vault password for grading purposes is stored in a separate file named vault_pass.txt located in the root directory.

### 4. Running the Playbook
Execute the main playbook from your controller (Kali) machine. Ansible will prompt you to enter the Vault password to decrypt vault.yml.
```
# Execute the full deployment
ansible-playbook -i inventory site.yml --ask-vault-pass
```
🔬 Verification
After the playbook runs successfully (reporting ok for all tasks), verify the deployment by performing the following steps:

1. Check Container Status
SSH into the target Ubuntu machine and confirm the container is running:
```
# On the Target Ubuntu VM
docker ps
# Output should show the 'flaskapp' container running on port 0.0.0.0:5000->5000/tcp
```
2. Access the Web Application
Open a web browser on your Kali machine or host system and navigate to the following URL, replacing [TARGET_IP] with the IP address of your Ubuntu VM:
```
http://[TARGET_IP]:5000
```
Expected Output:

The page should display the success message, confirming that the container successfully connected to the host database using the vaulted credentials:
```
Connected to Database Successfully!
```
🔨 Implementation Details
Database Connectivity: The webapp role passes the database connection details (host IP: 172.17.0.1, user, and password) as Environment Variables to the Docker container.

Security: The Flask application (app.py) is configured to read all credentials from these environment variables, ensuring that no secrets are hardcoded in the source code.

Idempotency: All tasks (package installation, user creation, file copying) are written to be idempotent, meaning running the playbook multiple times will not cause errors or unintended changes.
