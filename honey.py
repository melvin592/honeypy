#Libraries
import argparse
from ssh_honeypot import *
from web_honeypot import *
#parse arguments

if __name__ =="__main__":
    parser=argparse.ArgumentParser()

    parser.add_argument('-a','--address',type=str,required=True)
    parser.add_argument('-p','--port',type=int,required=True)
    parser.add_argument('-u','--username',type=str)
    parser.add_argument('-pw','--password',type=str)
    parser.add_argument('-s','--ssh',action="store_true")
    parser.add_argument('-w','--http',action="store_true")

    args = parser.parse_args()
    def run_web_honeypot(port, username=None, password=None):
        app.run(host="0.0.0.0", port=port, debug=False)

    try:
        if args.ssh:
            print("[-]Running the ssh honeypot")
            honeypot(args.address,args.port,args.username,args.password)
            if not args.username:
                username=None
            if not args.password:
                password=None
                   
        elif args.http:
            print("[-] Running the http honeypot")
            if not args.username:
                args.username="admin"
            if not args.password:
                args.password="password"
            print(f"Port:{args.port} Username:{args.username} Password:{args.password}")
            run_web_honeypot(args.port,args.username,args.password)
            pass
        else:
            print("!!! ERROR !!!!\n")
            print("Choose a particular Honeypot either http or ssh")

    except:
        print("!!!!Hasta la vista!!!\n")
        print("exiting the honeypot bye bye")