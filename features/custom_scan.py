from ui.menus import show_custom_menu

module_map = {
    "1": "availability",
    "2": "dns_lookup",
    "3": "https_check",
    "4": "port_scanner",
    "5": "header_analysis",

}

def custom_scan():

    while True:
        choice = show_custom_menu().strip().upper()
        # Back to Main Menu
        if choice == "B":
            return None

        # Full Security Assessment
        if choice == "A":
            return "FULL_SCAN"

        # Multiple selections separated by spaces
        selections = choice.split()
        selected_modules = []
        valid = True
        for selection in selections:
            if selection in module_map:
                selected_modules.append(module_map[selection])
            else:
                print(f"\nInvalid selection: {selection}")
                valid = False
                break
        if valid:
            return selected_modules