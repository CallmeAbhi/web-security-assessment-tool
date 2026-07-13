def show_main_menu():
    print("1. Scans your target")
    print("2. Previous Reports")
    print("3. About")
    print("4. Exit")

    return input("\nEnter your choice > ").strip()

def show_custom_menu():
    
    print("========== Custom Scan ==========")
    print("1. Website Availability")
    print("2. DNS Information")
    print("3. HTTPS Verification")
    print("4. Port Scanning")
    print("5. Header Analysis")
    print("A. Full Security Assessment")
    print("B. Back to Main Menu")
    
    return input("\nEnter your choice > ").strip().lower()
