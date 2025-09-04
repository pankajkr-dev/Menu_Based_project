import streamlit as st
import subprocess
import os
import platform
import requests
import json
import base64
from datetime import datetime
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.impute import KNNImputer
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns
import cv2
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import psutil
import webbrowser
import pymongo
from twilio.rest import Client
import geocoder
from bs4 import BeautifulSoup

# Page configuration
st.set_page_config(
   
    page_title="DevOps Command",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        border-bottom: 2px solid #ff7f0e;
        padding-bottom: 5px;
        margin-bottom: 1rem;
    }
    .command-box {
        background-color: #f0f2f6;
        border-left: 4px solid #1f77b4;
        padding: 10px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">DevOps Command Center</h1>', unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("Navigation Menu")
    
    main_sections = {
        "Home": "home",
        "Red Hat Linux Commands": "redhat",
        "Docker Commands": "docker", 
        "Ansible Commands": "ansible",
        "Kubernetes Commands": "kubernetes",
        "AWS Commands": "aws",
        "JavaScript Tasks": "javascript",
        "Python Automation": "python_automation",
        "Machine Learning": "ml",
        "MongoDB": "mongodb",
        "DevOps Tools": "devops_tools"
    }
    
    selected_section = st.sidebar.selectbox("Select Section:", list(main_sections.keys()))
    section_key = main_sections[selected_section]
    
    # Display selected section
    if section_key == "home":
        show_home()
    elif section_key == "redhat":
        show_redhat_commands()
    elif section_key == "docker":
        show_docker_commands()
    elif section_key == "ansible":
        show_ansible_commands()
    elif section_key == "kubernetes":
        show_kubernetes_commands()
    elif section_key == "aws":
        show_aws_commands()
    elif section_key == "javascript":
        show_javascript_tasks()
    elif section_key == "python_automation":
        show_python_automation()
    elif section_key == "ml":
        show_ml_tasks()
    elif section_key == "mongodb":
        show_mongodb_tasks()
    elif section_key == "devops_tools":
        show_devops_tools()

def show_home():
    st.markdown('<div class="section-header">Welcome to DevOps Command Center</div>', unsafe_allow_html=True)
    
    # Add Name and Team Number
    st.markdown("""
    <div style="text-align: center; margin: 1rem 0; padding: 1rem; background-color: #f0f2f6; border-radius: 10px; border: 2px solid #1f77b4;">
        <h3 style="color: #1f77b4; margin: 0;">Name: <strong>Pankaj Kumar</strong> | Team No. <strong>28</strong></h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### Linux & System")
        st.write("- Red Hat Linux Commands")
        st.write("- System Administration")
        st.write("- File Operations")
        
    with col2:
        st.markdown("### Containerization")
        st.write("- Docker Commands")
        st.write("- Kubernetes Operations")
        st.write("- Container Management")
        
    with col3:
        st.markdown("### Cloud & Automation")
        st.write("- AWS Operations")
        st.write("- Ansible Playbooks")
        st.write("- Infrastructure as Code")
    
    st.markdown("---")
    
    col4, col5 = st.columns(2)
    
    with col4:
        st.markdown("### Web Technologies")
        st.write("- JavaScript Tasks")
        st.write("- API Integrations")
        st.write("- Browser Automation")
        
    with col5:
        st.markdown("### AI & Data")
        st.write("- Machine Learning Models")
        st.write("- Python Automation")
        st.write("- Data Processing")

def execute_command(command, shell=True):
    """Execute system command and return output"""
    try:
        result = subprocess.run(command, shell=shell, capture_output=True, text=True, timeout=30)
        return result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired:
        return "", "Command timed out", 1
    except Exception as e:
        return "", str(e), 1

def show_command_section(title, commands):
    """Display a section with commands"""
    st.markdown(f'<div class="section-header">{title}</div>', unsafe_allow_html=True)
    
    for cmd_name, cmd_text in commands.items():
        with st.expander(cmd_name):
            st.code(cmd_text, language="bash")
            if st.button(f"Execute: {cmd_name}", key=f"exec_{cmd_name}"):
                stdout, stderr, returncode = execute_command(cmd_text)
                if returncode == 0:
                    st.markdown(f'<div class="success-box">✅ Command executed successfully!</div>', unsafe_allow_html=True)
                    if stdout:
                        st.text("Output:")
                        st.code(stdout)
                else:
                    st.markdown(f'<div class="error-box">❌ Command failed!</div>', unsafe_allow_html=True)
                    if stderr:
                        st.text("Error:")
                        st.code(stderr)

def show_redhat_commands():
    st.markdown('<div class="section-header">Red Hat Linux Commands</div>', unsafe_allow_html=True)
    
    # System Information Commands
    system_commands = {
        "Show System Information": "uname -a",
        "Check OS Version": "cat /etc/redhat-release",
        "Display CPU Information": "lscpu",
        "Show Memory Usage": "free -h",
        "Display Disk Usage": "df -h",
        "Show Running Processes": "ps aux",
        "Display Network Interfaces": "ip addr show",
        "Check System Uptime": "uptime",
        "Show Kernel Version": "uname -r",
        "Display Hardware Information": "lshw -short"
    }
    
    # File and Directory Commands
    file_commands = {
        "List Directory Contents": "ls -la",
        "Show Current Directory": "pwd",
        "Create Directory": "mkdir -p /tmp/test_dir",
        "Copy Files": "cp /etc/passwd /tmp/passwd_backup",
        "Move/Rename Files": "mv /tmp/test_file /tmp/renamed_file",
        "Remove Files": "rm -f /tmp/test_file",
        "Find Files": "find /etc -name '*.conf' -type f | head -10",
        "Display File Content": "cat /etc/os-release",
        "Show File Permissions": "ls -l /etc/passwd",
        "Change File Permissions": "chmod 755 /tmp/test_file"
    }
    
    # Package Management (YUM/DNF)
    package_commands = {
        "Update Package List": "yum check-update || dnf check-update",
        "Install Package": "yum install -y htop || dnf install -y htop",
        "Remove Package": "yum remove -y package_name || dnf remove -y package_name",
        "Search Package": "yum search nginx || dnf search nginx",
        "Show Installed Packages": "yum list installed | head -20 || dnf list installed | head -20",
        "Show Package Info": "yum info bash || dnf info bash",
        "Clean Package Cache": "yum clean all || dnf clean all",
        "Update All Packages": "yum update -y || dnf update -y",
        "Show Package History": "yum history || dnf history",
        "List Repositories": "yum repolist || dnf repolist"
    }
    
    # Service Management (systemctl)
    service_commands = {
        "List All Services": "systemctl list-units --type=service",
        "Check Service Status": "systemctl status sshd",
        "Start Service": "systemctl start httpd",
        "Stop Service": "systemctl stop httpd",
        "Restart Service": "systemctl restart sshd",
        "Enable Service": "systemctl enable httpd",
        "Disable Service": "systemctl disable httpd",
        "Show Failed Services": "systemctl --failed",
        "Reload Systemd": "systemctl daemon-reload",
        "Show Service Logs": "journalctl -u sshd -n 20"
    }
    
    # Network Commands
    network_commands = {
        "Show Network Configuration": "ip addr show",
        "Display Routing Table": "ip route show",
        "Check Network Connectivity": "ping -c 4 google.com",
        "Show Network Statistics": "netstat -tuln",
        "Display ARP Table": "arp -a",
        "Show DNS Configuration": "cat /etc/resolv.conf",
        "Test Port Connectivity": "telnet google.com 80",
        "Show Firewall Rules": "iptables -L",
        "Display Network Interfaces": "nmcli device show",
        "Show Listening Ports": "ss -tuln"
    }
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["System Info", "File Operations", "Package Management", "Service Management", "Network"])
    
    with tab1:
        show_command_section("System Information", system_commands)
    
    with tab2:
        show_command_section("File and Directory Operations", file_commands)
    
    with tab3:
        show_command_section("Package Management", package_commands)
    
    with tab4:
        show_command_section("Service Management", service_commands)
    
    with tab5:
        show_command_section("Network Commands", network_commands)

def show_docker_commands():
    st.markdown('<div class="section-header"> Docker Commands</div>', unsafe_allow_html=True)
    
    # Basic Docker Commands
    basic_commands = {
        "Show Docker Version": "docker --version",
        "Display Docker Info": "docker info",
        "List Running Containers": "docker ps",
        "List All Containers": "docker ps -a",
        "List Docker Images": "docker images",
        "Pull Image": "docker pull nginx:latest",
        "Run Container": "docker run -d --name test-nginx -p 80:80 nginx:latest",
        "Stop Container": "docker stop test-nginx",
        "Remove Container": "docker rm test-nginx",
        "Remove Image": "docker rmi nginx:latest"
    }
    
    # Container Management
    container_commands = {
        "Execute Command in Container": "docker exec -it container_name /bin/bash",
        "Show Container Logs": "docker logs container_name",
        "Inspect Container": "docker inspect container_name",
        "Show Container Stats": "docker stats",
        "Copy Files to Container": "docker cp file.txt container_name:/path/",
        "Copy Files from Container": "docker cp container_name:/path/file.txt ./",
        "Restart Container": "docker restart container_name",
        "Pause Container": "docker pause container_name",
        "Unpause Container": "docker unpause container_name",
        "Show Container Processes": "docker top container_name"
    }
    
    # Docker Build and Registry
    build_commands = {
        "Build Image": "docker build -t my-app:latest .",
        "Tag Image": "docker tag my-app:latest registry.com/my-app:v1.0",
        "Push Image": "docker push registry.com/my-app:v1.0",
        "Login to Registry": "docker login registry.com",
        "Search Images": "docker search nginx",
        "Show Image History": "docker history nginx:latest",
        "Save Image to File": "docker save -o nginx.tar nginx:latest",
        "Load Image from File": "docker load -i nginx.tar",
        "Prune Unused Images": "docker image prune -a",
        "Show Image Layers": "docker inspect nginx:latest"
    }
    
    # Docker Compose
    compose_commands = {
        "Start Services": "docker-compose up -d",
        "Stop Services": "docker-compose down",
        "Show Service Status": "docker-compose ps",
        "View Service Logs": "docker-compose logs service_name",
        "Scale Service": "docker-compose up -d --scale web=3",
        "Build Services": "docker-compose build",
        "Pull Service Images": "docker-compose pull",
        "Execute in Service": "docker-compose exec service_name /bin/bash",
        "Restart Services": "docker-compose restart",
        "Remove Services": "docker-compose rm"
    }
    
    # Docker System
    system_commands = {
        "Show Docker System Usage": "docker system df",
        "Prune System": "docker system prune -a",
        "Show Docker Events": "docker events",
        "Create Docker Network": "docker network create my-network",
        "List Networks": "docker network ls",
        "Inspect Network": "docker network inspect bridge",
        "Create Volume": "docker volume create my-volume",
        "List Volumes": "docker volume ls",
        "Inspect Volume": "docker volume inspect my-volume",
        "Remove Unused Volumes": "docker volume prune"
    }
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Basic Commands", "Container Management", "Build & Registry", "Docker Compose", "System Management"])
    
    with tab1:
        show_command_section("Basic Docker Commands", basic_commands)
    
    with tab2:
        show_command_section("Container Management", container_commands)
    
    with tab3:
        show_command_section("Build and Registry", build_commands)
    
    with tab4:
        show_command_section("Docker Compose", compose_commands)
    
    with tab5:
        show_command_section("System Management", system_commands)

def show_ansible_commands():
    st.markdown('<div class="section-header">Ansible Commands</div>', unsafe_allow_html=True)
    
    # Basic Ansible Commands
    basic_commands = {
        "Check Ansible Version": "ansible --version",
        "Test Connection": "ansible all -m ping",
        "Run Ad-hoc Command": "ansible all -a 'uptime'",
        "Check Inventory": "ansible-inventory --list",
        "Show Host Facts": "ansible hostname -m setup",
        "Execute Playbook": "ansible-playbook playbook.yml",
        "Dry Run Playbook": "ansible-playbook playbook.yml --check",
        "Run with Verbose": "ansible-playbook playbook.yml -v",
        "Limit to Hosts": "ansible-playbook playbook.yml --limit webservers",
        "Use Different Inventory": "ansible-playbook -i inventory.ini playbook.yml"
    }
    
    # Ansible Modules
    module_commands = {
        "File Module": "ansible all -m file -a 'path=/tmp/test state=touch'",
        "Copy Module": "ansible all -m copy -a 'src=file.txt dest=/tmp/'",
        "Service Module": "ansible all -m service -a 'name=httpd state=started'",
        "Package Module": "ansible all -m yum -a 'name=nginx state=present'",
        "User Module": "ansible all -m user -a 'name=testuser state=present'",
        "Command Module": "ansible all -m command -a 'ls -la /tmp'",
        "Shell Module": "ansible all -m shell -a 'ps aux | grep nginx'",
        "Template Module": "ansible all -m template -a 'src=config.j2 dest=/etc/config'",
        "Git Module": "ansible all -m git -a 'repo=https://github.com/user/repo dest=/opt/repo'",
        "Cron Module": "ansible all -m cron -a 'name=backup minute=0 hour=2 job=/usr/local/bin/backup.sh'"
    }
    
    tab1, tab2 = st.tabs(["Basic Commands", "Modules"])
    
    with tab1:
        show_command_section("Basic Ansible Commands", basic_commands)
    
    with tab2:
        show_command_section("Ansible Modules", module_commands)

def show_kubernetes_commands():
    st.markdown('<div class="section-header">Kubernetes Commands</div>', unsafe_allow_html=True)
    
    # Basic kubectl Commands
    basic_commands = {
        "Show Kubectl Version": "kubectl version --client",
        "Get Cluster Info": "kubectl cluster-info",
        "Get Nodes": "kubectl get nodes",
        "Get All Resources": "kubectl get all",
        "Get Pods": "kubectl get pods",
        "Get Services": "kubectl get services",
        "Get Deployments": "kubectl get deployments",
        "Get Namespaces": "kubectl get namespaces",
        "Describe Node": "kubectl describe node node-name",
        "Show Current Context": "kubectl config current-context"
    }
    
    # Pod Management
    pod_commands = {
        "Create Pod": "kubectl run nginx --image=nginx:latest",
        "Get Pod Details": "kubectl describe pod pod-name",
        "Get Pod Logs": "kubectl logs pod-name",
        "Execute in Pod": "kubectl exec -it pod-name -- /bin/bash",
        "Port Forward": "kubectl port-forward pod-name 8080:80",
        "Delete Pod": "kubectl delete pod pod-name",
        "Get Pod YAML": "kubectl get pod pod-name -o yaml",
        "Watch Pods": "kubectl get pods -w",
        "Get Pods by Label": "kubectl get pods -l app=nginx",
        "Copy Files to Pod": "kubectl cp file.txt pod-name:/path/"
    }
    
    # Deployment Management
    deployment_commands = {
        "Create Deployment": "kubectl create deployment nginx --image=nginx:latest",
        "Scale Deployment": "kubectl scale deployment nginx --replicas=3",
        "Update Deployment": "kubectl set image deployment/nginx nginx=nginx:1.19",
        "Rollout Status": "kubectl rollout status deployment/nginx",
        "Rollout History": "kubectl rollout history deployment/nginx",
        "Rollback Deployment": "kubectl rollout undo deployment/nginx",
        "Expose Deployment": "kubectl expose deployment nginx --port=80 --type=LoadBalancer",
        "Delete Deployment": "kubectl delete deployment nginx",
        "Get Deployment YAML": "kubectl get deployment nginx -o yaml",
        "Patch Deployment": "kubectl patch deployment nginx -p '{\"spec\":{\"replicas\":5}}'"
    }
    
    tab1, tab2, tab3 = st.tabs(["Basic Commands", "Pod Management", "Deployments"])
    
    with tab1:
        show_command_section("Basic Kubectl Commands", basic_commands)
    
    with tab2:
        show_command_section("Pod Management", pod_commands)
    
    with tab3:
        show_command_section("Deployment Management", deployment_commands)

def show_aws_commands():
    st.markdown('<div class="section-header">AWS CLI Commands</div>', unsafe_allow_html=True)
    
    # EC2 Commands
    ec2_commands = {
        "List Instances": "aws ec2 describe-instances",
        "Launch Instance": "aws ec2 run-instances --image-id ami-12345678 --count 1 --instance-type t2.micro --key-name MyKeyPair",
        "Stop Instance": "aws ec2 stop-instances --instance-ids i-1234567890abcdef0",
        "Start Instance": "aws ec2 start-instances --instance-ids i-1234567890abcdef0",
        "Terminate Instance": "aws ec2 terminate-instances --instance-ids i-1234567890abcdef0",
        "Create Key Pair": "aws ec2 create-key-pair --key-name MyKeyPair --output text --query 'KeyMaterial' > MyKeyPair.pem",
        "List Key Pairs": "aws ec2 describe-key-pairs",
        "Create Security Group": "aws ec2 create-security-group --group-name my-sg --description 'My security group'",
        "List Security Groups": "aws ec2 describe-security-groups",
        "List AMIs": "aws ec2 describe-images --owners self"
    }
    
    # S3 Commands
    s3_commands = {
        "List Buckets": "aws s3 ls",
        "Create Bucket": "aws s3 mb s3://my-unique-bucket-name",
        "List Bucket Contents": "aws s3 ls s3://bucket-name",
        "Copy File to S3": "aws s3 cp file.txt s3://bucket-name/",
        "Copy from S3": "aws s3 cp s3://bucket-name/file.txt ./",
        "Sync Directory": "aws s3 sync ./local-folder s3://bucket-name/folder/",
        "Remove File": "aws s3 rm s3://bucket-name/file.txt",
        "Remove Bucket": "aws s3 rb s3://bucket-name --force",
        "Set Bucket Policy": "aws s3api put-bucket-policy --bucket bucket-name --policy file://policy.json",
        "Get Bucket Location": "aws s3api get-bucket-location --bucket bucket-name"
    }
    
    tab1, tab2 = st.tabs(["EC2", "S3"])
    
    with tab1:
        show_command_section("EC2 Commands", ec2_commands)
    
    with tab2:
        show_command_section("S3 Commands", s3_commands)

def show_javascript_tasks():
    st.markdown('<div class="section-header">JavaScript Tasks</div>', unsafe_allow_html=True)
    
    st.info("Note: These are JavaScript code examples. For actual implementation, you would need to run these in a web browser environment.")
    
    # Camera and Photo Tasks
    st.markdown("### Camera and Photo Tasks")
    
    with st.expander("Take Photo Using JavaScript"):
        st.code("""
// Take Photo Using JavaScript
async function takePhoto() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        const video = document.createElement('video');
        video.srcObject = stream;
        video.play();
        
        const canvas = document.createElement('canvas');
        const context = canvas.getContext('2d');
        
        setTimeout(() => {
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            context.drawImage(video, 0, 0);
            
            const imageData = canvas.toDataURL('image/png');
            console.log('Photo captured:', imageData);
            
            // Stop the stream
            stream.getTracks().forEach(track => track.stop());
        }, 3000);
        
    } catch (error) {
        console.error('Error accessing camera:', error);
    }
}

// Call the function
takePhoto();
""", language="javascript")
    
    with st.expander("Send Email Using JavaScript"):
        st.code("""
// Send Email Using EmailJS
function sendEmail() {
    emailjs.init("YOUR_PUBLIC_KEY");
    
    const templateParams = {
        from_name: "Your Name",
        to_email: "recipient@example.com",
        message: "Hello from JavaScript!"
    };
    
    emailjs.send("YOUR_SERVICE_ID", "YOUR_TEMPLATE_ID", templateParams)
        .then((response) => {
            console.log('Email sent successfully!', response.status, response.text);
            alert('Email sent successfully!');
        })
        .catch((error) => {
            console.error('Failed to send email:', error);
            alert('Failed to send email');
        });
}

// HTML: Include EmailJS library
// <script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@3/dist/email.min.js"></script>
""", language="javascript")

def show_python_automation():
    st.markdown('<div class="section-header">Python Automation Tasks</div>', unsafe_allow_html=True)
    
    # System Information
    st.markdown("### 💾 System Information")
    
    with st.expander("Check RAM Usage"):
        if st.button("Get RAM Usage", key="ram_usage"):
            try:
                # Get memory information
                memory = psutil.virtual_memory()
                swap = psutil.swap_memory()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Total RAM", f"{memory.total / (1024**3):.2f} GB")
                    st.metric("Available RAM", f"{memory.available / (1024**3):.2f} GB")
                    st.metric("Used RAM", f"{memory.used / (1024**3):.2f} GB")
                    st.metric("RAM Usage %", f"{memory.percent}%")
                
                with col2:
                    st.metric("Total Swap", f"{swap.total / (1024**3):.2f} GB")
                    st.metric("Used Swap", f"{swap.used / (1024**3):.2f} GB")
                    st.metric("Free Swap", f"{swap.free / (1024**3):.2f} GB")
                    st.metric("Swap Usage %", f"{swap.percent}%")
                
                # Create a simple bar chart
                ram_data = {
                    'Memory Type': ['Used RAM', 'Available RAM', 'Used Swap', 'Free Swap'],
                    'Size (GB)': [
                        memory.used / (1024**3),
                        memory.available / (1024**3),
                        swap.used / (1024**3),
                        swap.free / (1024**3)
                    ]
                }
                
                df = pd.DataFrame(ram_data)
                st.bar_chart(df.set_index('Memory Type'))
                
            except Exception as e:
                st.error(f"Error getting RAM information: {e}")
        
        st.code("""
# Python code to read RAM usage
import psutil

def get_ram_usage():
    # Get memory information
    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()
    
    print(f"Total RAM: {memory.total / (1024**3):.2f} GB")
    print(f"Available RAM: {memory.available / (1024**3):.2f} GB")
    print(f"Used RAM: {memory.used / (1024**3):.2f} GB")
    print(f"RAM Usage: {memory.percent}%")
    
    print(f"Total Swap: {swap.total / (1024**3):.2f} GB")
    print(f"Used Swap: {swap.used / (1024**3):.2f} GB")
    print(f"Swap Usage: {swap.percent}%")

get_ram_usage()
""", language="python")

def show_ml_tasks():
    st.markdown('<div class="section-header">🤖 Machine Learning Tasks</div>', unsafe_allow_html=True)
    
    st.markdown("### Data Analysis and Machine Learning")
    
    # Generate sample data
    if 'sample_data' not in st.session_state:
        np.random.seed(42)
        n_samples = 1000
        
        # Generate features
        feature1 = np.random.normal(0, 1, n_samples)
        feature2 = np.random.normal(0, 1, n_samples)
        feature3 = np.random.normal(0, 1, n_samples)
        
        # Generate target with some relationship to features
        target = 2 * feature1 + 1.5 * feature2 - 0.8 * feature3 + np.random.normal(0, 0.5, n_samples)
        
        # Introduce some missing values in target
        missing_indices = np.random.choice(n_samples, size=int(n_samples * 0.2), replace=False)
        target[missing_indices] = np.nan
        
        # Create DataFrame
        df = pd.DataFrame({
            'Feature1': feature1,
            'Feature2': feature2,
            'Feature3': feature3,
            'Target_Y': target
        })
        
        st.session_state.sample_data = df
    
    df = st.session_state.sample_data
    
    # Display data overview
    st.markdown("#### Dataset Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Samples", len(df))
    with col2:
        st.metric("Missing Y Values", df['Target_Y'].isna().sum())
    with col3:
        st.metric("Complete Y Values", df['Target_Y'].notna().sum())
    
    st.dataframe(df.head(10))
    
    # Task 1: Imputation Analysis
    st.markdown("### Task 1: Missing Value Imputation Analysis")
    
    with st.expander("Analyze Different Imputation Techniques"):
        if st.button("Run Imputation Analysis", key="imputation_analysis"):
            # Prepare data
            X = df[['Feature1', 'Feature2', 'Feature3']].values
            y = df['Target_Y'].values
            
            # Find missing and non-missing indices
            missing_mask = np.isnan(y)
            complete_mask = ~missing_mask
            
            X_complete = X[complete_mask]
            y_complete = y[complete_mask]
            X_missing = X[missing_mask]
            
            st.write(f"**Complete samples:** {len(X_complete)}")
            st.write(f"**Missing samples:** {len(X_missing)}")
            
            # Different imputation methods
            imputation_methods = {
                'Mean': np.mean(y_complete),
                'Median': np.median(y_complete),
                'Mode': np.mean(y_complete),  # For continuous, mode ≈ mean
                'KNN (k=5)': 'knn_5',
                'Linear Regression': 'linear_reg'
            }
            
            results = {}
            
            # Simple statistical imputation
            for method, value in imputation_methods.items():
                if isinstance(value, (int, float)):
                    y_imputed = y.copy()
                    y_imputed[missing_mask] = value
                    mse = np.mean((y_imputed[complete_mask] - y[complete_mask])**2)
                    results[method] = {'MSE': mse, 'Imputed_Value': value}
            
            # KNN Imputation
            try:
                knn_imputer = KNNImputer(n_neighbors=5)
                df_imputed = df.copy()
                df_imputed_knn = pd.DataFrame(
                    knn_imputer.fit_transform(df_imputed),
                    columns=df.columns
                )
                y_knn = df_imputed_knn['Target_Y'].values
                mse_knn = np.mean((y_knn[complete_mask] - y[complete_mask])**2)
                results['KNN (k=5)'] = {'MSE': mse_knn, 'Method': 'KNN Imputation'}
            except Exception as e:
                st.warning(f"KNN Imputation error: {e}")
            
            # Linear Regression Imputation
            try:
                lr_model = LinearRegression()
                lr_model.fit(X_complete, y_complete)
                y_pred_missing = lr_model.predict(X_missing)
                
                y_lr_imputed = y.copy()
                y_lr_imputed[missing_mask] = y_pred_missing
                mse_lr = np.mean((y_lr_imputed[complete_mask] - y[complete_mask])**2)
                results['Linear Regression'] = {'MSE': mse_lr, 'R2_Score': lr_model.score(X_complete, y_complete)}
            except Exception as e:
                st.warning(f"Linear Regression error: {e}")
            
            # Display results
            st.markdown("#### Imputation Methods Comparison")
            
            results_df = pd.DataFrame([
                {'Method': method, 'MSE': data.get('MSE', 0)} 
                for method, data in results.items()
            ])
            
            st.dataframe(results_df.sort_values('MSE'))
            
            # Best method recommendation
            best_method = min(results.items(), key=lambda x: x[1].get('MSE', float('inf')))
            st.success(f"🏆 **Best Method:** {best_method[0]} (MSE: {best_method[1]['MSE']:.4f})")
            
            # Visualization
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            
            # Plot 1: MSE comparison
            methods = list(results.keys())
            mse_values = [results[method]['MSE'] for method in methods]
            
            ax1.bar(methods, mse_values)
            ax1.set_title('MSE Comparison of Imputation Methods')
            ax1.set_ylabel('Mean Squared Error')
            ax1.tick_params(axis='x', rotation=45)
            
            # Plot 2: Missing vs Complete data distribution
            ax2.hist(y[complete_mask], alpha=0.7, label='Complete Data', bins=20)
            if 'Linear Regression' in results:
                ax2.hist(y_lr_imputed[missing_mask], alpha=0.7, label='Imputed Data (LR)', bins=20)
            ax2.set_title('Distribution: Complete vs Imputed Data')
            ax2.set_xlabel('Target Value')
            ax2.set_ylabel('Frequency')
            ax2.legend()
            
            plt.tight_layout()
            st.pyplot(fig)

def show_mongodb_tasks():
    st.markdown('<div class="section-header">MongoDB Operations</div>', unsafe_allow_html=True)
    
    st.markdown("### MongoDB in Docker")
    
    with st.expander("Run MongoDB Server in Docker"):
        st.markdown("#### 📋 Step-by-Step MongoDB Docker Setup")
        
        docker_commands = {
            "Pull MongoDB Image": "docker pull mongo:latest",
            "Run MongoDB Container": "docker run -d --name mongodb -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=password mongo:latest",
            "Check Container Status": "docker ps",
            "Access MongoDB Shell": "docker exec -it mongodb mongosh -u admin -p password",
            "Stop MongoDB Container": "docker stop mongodb",
            "Remove MongoDB Container": "docker rm mongodb",
            "Run with Volume Mount": "docker run -d --name mongodb -p 27017:27017 -v mongodb_data:/data/db -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=password mongo:latest",
            "View Container Logs": "docker logs mongodb",
            "Create MongoDB Network": "docker network create mongo-network",
            "Run MongoDB with Network": "docker run -d --name mongodb --network mongo-network -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=password mongo:latest"
        }
        
        for cmd_name, cmd_text in docker_commands.items():
            st.markdown(f"**{cmd_name}:**")
            st.code(cmd_text, language="bash")
            if st.button(f"Execute: {cmd_name}", key=f"mongo_{cmd_name}"):
                stdout, stderr, returncode = execute_command(cmd_text)
                if returncode == 0:
                    st.success("✅ Command executed successfully!")
                    if stdout:
                        st.code(stdout)
                else:
                    st.error("❌ Command failed!")
                    if stderr:
                        st.code(stderr)

def show_devops_tools():
    st.markdown('<div class="section-header">DevOps Tools Commands</div>', unsafe_allow_html=True)
    
    # Git Commands
    st.markdown("###Git Commands")
    git_commands = {
        "Initialize Repository": "git init",
        "Clone Repository": "git clone https://github.com/user/repo.git",
        "Check Status": "git status",
        "Add Files": "git add .",
        "Commit Changes": "git commit -m 'Your commit message'",
        "Push to Remote": "git push origin main",
        "Pull from Remote": "git pull origin main",
        "Create Branch": "git checkout -b new-feature",
        "Switch Branch": "git checkout main",
        "Merge Branch": "git merge feature-branch",
        "View Commit History": "git log --oneline",
        "Show Differences": "git diff",
        "Stash Changes": "git stash",
        "Apply Stash": "git stash apply",
        "Reset to Previous Commit": "git reset --hard HEAD~1"
    }
    
    show_command_section("Git Version Control", git_commands)
    
    # Jenkins Commands  
    st.markdown("### Jenkins Commands")
    jenkins_commands = {
        "Start Jenkins": "sudo systemctl start jenkins",
        "Stop Jenkins": "sudo systemctl stop jenkins",
        "Restart Jenkins": "sudo systemctl restart jenkins",
        "Check Jenkins Status": "sudo systemctl status jenkins",
        "View Jenkins Logs": "sudo journalctl -u jenkins -f",
        "Install Jenkins (Ubuntu)": "wget -q -O - https://pkg.jenkins.io/debian/jenkins.io.key | sudo apt-key add - && sudo sh -c 'echo deb https://pkg.jenkins.io/debian binary/ > /etc/apt/sources.list.d/jenkins.list' && sudo apt update && sudo apt install jenkins",
        "Change Jenkins Port": "sudo sed -i 's/HTTP_PORT=8080/HTTP_PORT=8081/g' /etc/default/jenkins",
        "Jenkins CLI Download": "wget http://localhost:8080/jnlpJars/jenkins-cli.jar",
        "List Jenkins Jobs": "java -jar jenkins-cli.jar -s http://localhost:8080/ list-jobs",
        "Build Jenkins Job": "java -jar jenkins-cli.jar -s http://localhost:8080/ build job-name"
    }
    
    show_command_section("Jenkins CI/CD", jenkins_commands)
    
    # Terraform Commands
    st.markdown("### Terraform Commands")
    terraform_commands = {
        "Initialize Terraform": "terraform init",
        "Validate Configuration": "terraform validate",
        "Plan Infrastructure": "terraform plan",
        "Apply Changes": "terraform apply",
        "Destroy Infrastructure": "terraform destroy",
        "Show Current State": "terraform show",
        "List Resources": "terraform state list",
        "Format Code": "terraform fmt",
        "Create Workspace": "terraform workspace new production",
        "Switch Workspace": "terraform workspace select production",
        "Import Resource": "terraform import aws_instance.example i-1234567890abcdef0",
        "Refresh State": "terraform refresh",
        "Output Variables": "terraform output",
        "Graph Dependencies": "terraform graph | dot -Tsvg > graph.svg",
        "Taint Resource": "terraform taint aws_instance.example"
    }
    
    show_command_section("Terraform Infrastructure", terraform_commands)

if __name__ == "__main__":
    main()
