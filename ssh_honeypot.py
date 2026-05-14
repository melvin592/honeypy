import logging
import socket
import paramiko
import threading
import requests

from datetime import datetime
from logging.handlers import RotatingFileHandler
import time
import random
import string

def endless_ssh(client):
    """Sends infinite fake SSH banner to trap attacker forever"""
    try:
        print(f"[*] Attacker trapped in EndlessSSH! 😂")
        send_discord_alert(
            "😂 ATTACKER TRAPPED IN ENDLESS SSH!",
            f"**Verdict:** They tried rm -rf and now they're stuck FOREVER 💀\n"
            f"**Status:** Sending infinite banner...",
            color=0x00ff00
        )
        while True:
            # Send random fake banner line forever
            random_line = ''.join(
                random.choices(
                    string.ascii_letters + string.digits, 
                    k=random.randint(10, 32)
                )
            )
            client.send(f"SSH-2.0-{random_line}\r\n".encode())
            time.sleep(random.uniform(1, 10))  # slow drip to waste their time
    except Exception:
        print(f"[*] Attacker disconnected from EndlessSSH trap")

# ─── CONFIG ───────────────────────────────────────────────
SSH_BANNER = "SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.6"
host_key = paramiko.RSAKey(filename='server.key')
DISCORD_WEBHOOK = 'paste ur api here'

# ─── LOGGERS ──────────────────────────────────────────────
logging_format = logging.Formatter("%(message)s")

funnel_logger = logging.getLogger("funnelLogger")
funnel_logger.setLevel(logging.INFO)
funnel_handler = RotatingFileHandler("audit.log", maxBytes=2000, backupCount=5)
funnel_handler.setFormatter(logging_format)
funnel_logger.addHandler(funnel_handler)

creds_logger = logging.getLogger("CredsLogger")
creds_logger.setLevel(logging.INFO)
creds_handler = RotatingFileHandler("cmd_audit.log", maxBytes=2000, backupCount=5)
creds_handler.setFormatter(logging_format)
creds_logger.addHandler(creds_handler)

# ─── DISCORD ALERT ────────────────────────────────────────
def send_discord_alert(title, message, color=0xff0000):
    try:
        payload = {
            "embeds": [{
                "title": title,
                "description": message,
                "color": color,
                "footer": {"text": "HoneyPot Alert System \U0001f36f"}
            }]
        }
        requests.post(DISCORD_WEBHOOK, json=payload)
    except Exception as e:
        print(f"Discord error: {e}")

# ─── IP GEOLOCATION ───────────────────────────────────────
def get_ip_info(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        data = response.json()
        if data['status'] == 'success':
            return {
                'country': data.get('country', 'Unknown'),
                'city': data.get('city', 'Unknown'),
                'isp': data.get('isp', 'Unknown'),
                'org': data.get('org', 'Unknown'),
            }
    except:
        pass
    return {'country': 'Unknown', 'city': 'Unknown', 'isp': 'Unknown', 'org': 'Unknown'}

# ─── EMULATED SHELL ───────────────────────────────────────
import threading
import time
import random


def emulated_shell(channel, client_IP, command_history):
    channel.send(b'\r\nroot@ip-172-31-45-123:~# ')
    command = b""

    while True:
        char = channel.recv(1)

        if not char:
            channel.close()
            break

        channel.send(char)
        command += char

        if char == b'\n':
            cmd = command.strip()
            cmd_decoded = cmd.decode(errors="ignore")

            if cmd == b'':
                channel.send(b'root@ip-172-31-45-123:~# ')
                command = b""
                continue

            command_history.append(cmd_decoded)

            response = b""

            # EXIT
            if cmd == b'exit':
                channel.send(b'\nGoodbye! stay safe bestie \xf0\x9f\x92\x80\r\n')
                channel.close()
                break

            # HELP
            elif cmd in [b'help', b'--help']:
                response = (
                    b'\nAvailable commands:\n'
                    b'  ls, cd, cat, wget, sudo, rm -rf\n'
                    b'  hack, matrix, rickroll, history\n'
                    b'\nWARNING: All commands logged \xf0\x9f\x92\x80\r\n'
                )

            # HACK
            elif cmd.startswith(b'hack'):
                response = (
                    b'\n[*] Initializing hack sequence...\n'
                    b'[##########] 100%\n'
                    b'[!] WAIT A MINUTE\n'
                    b'[!] ur the one getting hacked bestie \xf0\x9f\x92\x80\r\n'
                )

            # MATRIX
            elif cmd == b'matrix':
                response = (
                    b'\n>>> ENTERING THE MATRIX <<<\n'
                    b'01001000 01100101 01101100 01110000\n'
                    b'"Help I am trapped!"\n'
                    b'too late bestie \xf0\x9f\x92\x80\r\n'
                )

            # RICKROLL
            elif cmd == b'rickroll':
                response = (
                    b'\nNever gonna give you up \xf0\x9f\x8e\xb5\n'
                    b'Never gonna let you down \xf0\x9f\x8e\xb5\r\n'
                )

            # CLEAR
            elif cmd == b'clear':
                response = b'\n' * 50

            # DATE
            elif cmd == b'date':
                response = b"\nTime: ur cooked o'clock \xf0\x9f\x92\x80\r\n"

            # HISTORY
            elif cmd == b'history':
                response = (
                    b'\n1  ssh root@victim\n'
                    b'2  rm -rf /\n'
                    b'3  ITS A HONEYPOT \xf0\x9f\x92\x80\r\n'
                )

            # SUDO
            elif cmd.startswith(b'sudo'):
                response = (
                    b'\n[sudo] password for root:\n'
                    b'Sorry, try again.\n'
                    b'sudo: 3 incorrect attempts\r\n'
                )

            # RM -RF — infinite SSH trap
            elif cmd.startswith(b'rm -rf') or cmd.startswith(b'sudo rm'):
                channel.send(
                    b'\nremoving /etc...\n'
                    b'removing /var...\n'
                    b'removing /usr...\n'
                    b'...\n'
                    b'[!] SYSTEM CRITICAL ERROR\n'
                    b'[!] Redirecting...\r\n'
                )
                channel.send(b'root@ip-172-31-45-123:~# ')

                def infinite_trap():
                    banners = [
                        b'SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.6\r\n',
                        b'SSH-2.0-OpenSSH_7.4\r\n',
                        b'SSH-2.0-PuTTY_Release_0.79\r\n',
                    ]
                    try:
                        while True:
                            channel.send(random.choice(banners))
                            time.sleep(1.5)
                            fake_ip = (
                                f'{random.randint(1,254)}.'
                                f'{random.randint(1,254)}.'
                                f'{random.randint(1,254)}.'
                                f'{random.randint(1,254)}'
                            )
                            channel.send(
                                f'\r\nroot@ip-172-31-45-123:~# ssh root@{fake_ip}\r\n'
                                .encode()
                            )
                            time.sleep(1)
                            for _ in range(3):
                                channel.send(f"root@{fake_ip}'s password: ".encode())
                                time.sleep(2)
                                channel.send(b'\nPermission denied, please try again.\n')
                            channel.send(b'\r\n[!] pivoting to next node...\r\n')
                            time.sleep(1)
                    except Exception:
                        pass

                threading.Thread(target=infinite_trap, daemon=True).start()
                command = b""
                continue

            # WGET
            elif cmd.startswith(b'wget'):
                response = b'\nDownloading... Done \xf0\x9f\x92\x80\r\n'

            # CURL
            elif cmd.startswith(b'curl'):
                response = b'\n{"status":"gotcha"}\r\n'

            # LS
            elif cmd.startswith(b'ls'):
                response = b'\nconfig.json\ncredentials.txt\nmeme.txt\nsecret_files/\r\n'

            # CAT
            elif cmd == b'cat meme.txt':
                response = b'\n=^.^= guard cat says hi \xf0\x9f\x92\x80\r\n'

            elif cmd == b'cat credentials.txt':
                response = (
                    b'\nusername=admin\npassword=12345\n'
                    b'[!] bait file accessed \xf0\x9f\x92\x80\r\n'
                )

            elif cmd == b'cat /etc/passwd':
                response = b'\nroot:x:0:0:root:/root:/bin/bash\r\n'

            # WHOAMI
            elif cmd == b'whoami':
                response = b'\nroot\r\n'

            # ID
            elif cmd == b'id':
                response = b'\nuid=0(root)\r\n'

            # UPTIME
            elif cmd == b'uptime':
                response = b'\nup 47 days\r\n'

            # ENV
            elif cmd in [b'env', b'printenv']:
                response = b'\nAWS_KEY=fake_key\nDB_PASS=123\r\n'

            # UNKNOWN
            else:
                response = f'\nbash: command not found: {cmd_decoded}\r\n'.encode()

            channel.send(response)
            channel.send(b'root@ip-172-31-45-123:~# ')
            command = b""
# ─── SSH SERVER CLASS ─────────────────────────────────────
class Server(paramiko.server.ServerInterface):
    def __init__(self, client_IP, input_username=None, input_password=None):
        self.event = threading.Event()
        self.client_IP = client_IP
        self.input_username = input_username
        self.input_password = input_password

    def check_channel_request(self, kind: str, chanid: int) -> int:
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED

    def get_allowed_auths(self, username):
        return "password"

    def check_auth_password(self, username, password):
        funnel_logger.info(f"Client {self.client_IP} attempted login - Username: {username} Password: {password}")
        creds_logger.info(f"{self.client_IP}, {username}, {password}")
        return paramiko.AUTH_SUCCESSFUL

    def check_channel_shell_request(self, channel):
        self.event.set()
        return True

    def check_pty_request(self, channel, term, width, height, pixelwidth, pixelheight, modes):
        return True

    def channel_exec_request(self, channel, command):
        command = str(command)
        return True

# ─── CLIENT HANDLER ───────────────────────────────────────
def client_handler(client, addr, username, password):
    client_IP = addr[0]
    print(f"Connection from {client_IP}")
    start_time = datetime.now()
    command_history = []

    # Get IP info
    ip_info = get_ip_info(client_IP)
    country_memes = {
        'China': 'ayo bestie \xf0\x9f\x92\x80',
        'Russia': 'privyet bestie ur cooked \xf0\x9f\x92\x80',
        'United States': 'bruh ur hacking from the US? bold move \xf0\x9f\x92\x80',
        'India': 'ayo bhai what are you doing \xf0\x9f\x92\x80',
        'Brazil': 'eae brother caiu na armadilha \xf0\x9f\x92\x80',
    }
    country = ip_info['country']
    meme = country_memes.get(country, f'greetings from {country} bestie \xf0\x9f\x92\x80')

    send_discord_alert(
        "\U0001f6a8 NEW INTRUDER DETECTED!",
        f"**IP:** `{client_IP}`\n"
        f"**Time:** `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`\n"
        f"**Country:** `{ip_info['country']}` \U0001f30d\n"
        f"**City:** `{ip_info['city']}`\n"
        f"**ISP:** `{ip_info['isp']}`\n"
        f"**Port:** `2233`\n"
        f"**Vibe Check:** {meme}"
    )

    try:
        transport = paramiko.Transport(client)
        transport.local_version = SSH_BANNER
        ssh_server = Server(client_IP=client_IP, input_username=username, input_password=password)
        transport.add_server_key(host_key)
        transport.start_server(server=ssh_server)
        channel = transport.accept(100)
        if channel is None:
            print("No channel")
            return
        standard_banner = (
            "\r\nWelcome to Ubuntu 22.04.3 LTS (GNU/Linux 5.15.0-1034-aws x86_64)\r\n"
            "\r\n"
            " * Documentation:  https://help.ubuntu.com\r\n"
            " * Management:     https://landscape.canonical.com\r\n"
            "\r\n"
            "  System load:  0.08               Processes:             127\r\n"
            "  Usage of /:   45.2% of 98.3GB   Users logged in:       0\r\n"
            "  Memory usage: 23%                IPv4 address: 172.31.45.123\r\n"
            "\r\n"
            "Last login: Sun Dec 31 09:15:42 2023 from 185.220.101.45\r\n"
            "\r\n"
        )
        channel.send(standard_banner)
        emulated_shell(channel, client_IP, command_history)

    except Exception as error:
        print(error)
        print("!!!! ERROR CONNECTION FAILED !!!!")

    finally:
        end_time = datetime.now()
        duration = end_time - start_time
        minutes = int(duration.total_seconds() // 60)
        seconds = int(duration.total_seconds() % 60)

        if command_history:
            history_text = '\n'.join([f"`{c}`" for c in command_history])
        else:
            history_text = '`No commands executed`'

        if duration.total_seconds() < 30:
            time_meme = "they left faster than my last situationship \xf0\x9f\x92\x80"
        elif duration.total_seconds() < 120:
            time_meme = "short visit but we got everything we need \U0001f608"
        else:
            time_meme = "bro really stayed for a while lmaoo \xf0\x9f\x92\x80"

        send_discord_alert(
            "\U0001f4ca INTRUDER SESSION SUMMARY",
            f"**IP:** `{client_IP}`\n"
            f"**Duration:** `{minutes}m {seconds}s`\n"
            f"**Vibe:** {time_meme}\n"
            f"**Commands Executed:**\n{history_text}",
            color=0x00ff00
        )
        try:
            transport.close()
        except Exception as error:
            print(error)
        client.close()
def start_endless_ssh(address="0.0.0.0", port=2222):
    endless_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    endless_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    endless_socket.bind((address, port))
    endless_socket.listen(100)
    print(f"[*] EndlessSSH trap listening on {address}:{port}")
    while True:
        try:
            client, addr = endless_socket.accept()
            print(f"[*] Attacker {addr[0]} walked into EndlessSSH trap!")
            endless_thread = threading.Thread(
                target=endless_ssh,
                args=(client,)
            )
            endless_thread.start()
        except Exception as e:
            print(f"EndlessSSH error: {e}")

# ─── MAIN HONEYPOT ────────────────────────────────────────
def honeypot(address, port, username, password):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((address, port))
    server_socket.listen(100)
    print(f"SSH Honeypot listening on {address}:{port}")
    while True:
        try:
            client, addr = server_socket.accept()
            honeypot_thread = threading.Thread(
                target=client_handler,
                args=(client, addr, username, password)
            )
            honeypot_thread.start()
        except Exception as error:
            print(error)
            print("!!!! ERROR ACCEPTING CONNECTION !!!!")

if __name__ == "__main__":
    # Start EndlessSSH trap on port 2222
    endless_thread = threading.Thread(
        target=start_endless_ssh,
        args=("0.0.0.0", 2222)
    )
    endless_thread.daemon = True
    endless_thread.start()

    # Start main honeypot on port 2233
    honeypot("0.0.0.0", 2233, None, None)