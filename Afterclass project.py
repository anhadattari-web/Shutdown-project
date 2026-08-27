def shutdown(choice="no"):
    if choice == "yes":
        print("Shutting down")
    elif choice == "no":
        print("Abort shutdown")
    else:
        print("Sorry")

choice = input("Do you want to shut down the system? ")
shutdown(choice)