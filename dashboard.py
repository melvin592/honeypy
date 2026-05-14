from flask import Flask, render_template
import json
import os

app = Flask(__name__)

def parse_logs():
    attackers = {}
    
    # Read audit.log (login attempts)
    # Read cmd_audit.log (commands)
    if os.path.exists("cmd_audit.log"):
        with open("cmd_audit.log", "r") as f:
            for line in f:
                line = line.strip()
            if "Command" in line and "executed by" in line:
                try:
                    ip = line.split("executed by")[1].strip()
                    cmd = line.split("Command")[1].split("executed by")[0].strip()
                    if ip not in attackers:
                        attackers[ip] = {
                            "ip": ip,
                            "logins": [],
                            "commands": []
                        }
                    attackers[ip]["commands"].append(cmd)
                except:
                    pass
    # Read cmd_audit.log (commands)
    if os.path.exists("cmd_audit.log"):
        with open("cmd_audit.log", "r") as f:
            for line in f:
                line = line.strip()
                if "," in line:
                    try:
                        parts = line.split(",")
                        ip = parts[0].strip()
                        if ip not in attackers:
                            attackers[ip] = {
                                "ip": ip,
                                "logins": [],
                                "commands": []
                            }
                        attackers[ip]["commands"].append(line)
                    except:
                        pass

    return attackers

@app.route("/")
def dashboard():
    attackers = parse_logs()
    total_attacks = len(attackers)
    total_commands = sum(len(a["commands"]) for a in attackers.values())
    total_logins = sum(len(a["logins"]) for a in attackers.values())
    return render_template(
        "dashboard.html",
        attackers=attackers,
        total_attacks=total_attacks,
        total_commands=total_commands,
        total_logins=total_logins
    )

if __name__ == "__main__":
    app.run(debug=True, port=5050)