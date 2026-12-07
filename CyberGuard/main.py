from scanner import scan_network, scan_ports
from history import view_history
from security import security_alerts
from database import initialize_database

initialize_database()


while True:
    print("========================")
    print("       CYBERGUARD       ")
    print("========================")

    print("1. Scan network")
    print("2. Scan ports")
    print("3. View scan history")
    print("4. Security alerts ")
    print("5. Exit")

    choice = input("Select an option: ")

    print("You selected:", choice)


    if choice == "1":
        print("Scanning Networks ...")
        scan_network()
        print("Scan completed Successfully ")
    elif choice == "2":
        print("Scanning Ports...")
        scan_ports()
    elif choice == "3":
        print("View Scan history.....")
        view_history()
    elif choice == "4":
        view_history()
        print("Security Alert...")
    elif choice == "5":
        print("Closing Cyber Guard...")
        break
    else:
        print("Invalid option.Try Again.")
