# 🍯 HoneyPy — SSH & Web Honeypot

A full production honeypot system built in Python that traps attackers, 
logs their activity, and sends real-time Discord alerts.

## 🎯 Features

### SSH Honeypot
- Fake AWS Ubuntu server (looks 100% real)
- 20+ realistic shell commands
- Meme responses for attackers 😂
- Real-time Discord alerts
- Full command history logging

### SSH ENDLESS TRAP ADDED
- when an attacker type 'sudo rm' or 'rm -rf'
the attacker will be trap in loop until the attacker disconneted from the shell

### Web Honeypot (Fake Banking Portal)
- Professional SecureBank Pro login page
- XSS attack detection
- SQL Injection detection  
- Brute force detection (5+ attempts)
- Meme video pranks for each attack type
- Real-time Discord alerts

### Dashboard
- Live attacker monitoring
- Command history per IP
- Attack statistics
- Auto refreshes every 30 seconds

## 🛠️ Installation

### Requirements
- Python 3.10+
- pip

### Install dependencies
```bash
pip install -r requirements.txt
```

### Generate SSH key
```bash
ssh-keygen -t rsa -f server.key
```

## 🚀 Usage

### Run SSH Honeypot
```bash
python honey.py -a 0.0.0.0 -p 2233 -s
```

### Run Web Honeypot
```bash
python honey.py -a 0.0.0.0 -p 5001 -w
```

### Run Dashboard
```bash
python dashboard.py
```

## 🧪 Testing

### Test XSS Detection
Enter in username field:- <script>alert('xss')</script>
random letter in password box


### Test SQL Injection Detection
Enter in username field: ' OR 1=1--
random letter in password box




### Test Brute Force Detection
Login 5+ times with wrong credentials

## 📊 Architecture





## ⚠️ Disclaimer
This tool is for educational purposes only.
Only deploy on systems you own or have permission to monitor.

## 🛠️ Built With
- Python
- Paramiko (SSH)
- Flask (Web)
- Discord Webhooks
- HTML/CSS

## 👨‍💻 Author
Melvin Jones Sehar