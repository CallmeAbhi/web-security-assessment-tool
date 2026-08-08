from ui.banner import show_banner
from ui.menus import show_main_menu
from ui.display import display_availability
from ui.display import display_dns
from ui.display import display_https
from ui.display import display_ports
from ui.display import display_header_analysis
from ui.display import display_assessment
from ui.display import display_recommendations
from ui.display import display_report
from utils.progress import show_progress
from features.assessment import generate_assessment
from features.custom_scan import custom_scan
from features.previous_reports import previous_reports
from features.about import about
from features.dns_lookup import get_dns_info
from features.availability import check_availability
from features.https_check import verify_https
from features.port_scanner import scan_ports
from features.header_analysis import analyze_headers
from features.recommendations import generate_recommendations
from features.report_generator import generate_report

# Module handler dictionary
module_handlers = {
    "availability": {
        "function": check_availability,
        "display": display_availability,
    },
    "dns_lookup": {
        "function": get_dns_info,
        "display": display_dns,
    },
    "https_check": {
        "function": verify_https,
        "display": display_https,
    },
    "port_scanner": {
        "function": scan_ports,
        "display": display_ports,
    },
    "header_analysis": {
        "function": analyze_headers,
        "display": display_header_analysis,
    },

}

while True:
    show_banner()
    choice = show_main_menu()
    match choice:

        case "1":
            selection = custom_scan()
            if selection is None:
                continue
            if selection == "FULL_SCAN":
                selected_modules = [
                "availability",
                "dns_lookup",
                "https_check",
                "port_scanner",
                "header_analysis",
                ]
                full_scan = True
            else:
                selected_modules = selection
                full_scan = False
            url = input("\nEnter Website URL > ").strip()
            scan_results = {}
            for index, module in enumerate(selected_modules, start=1):
                if module in module_handlers:
                    show_progress(current=index, total=len(selected_modules),message=f"Running {module.replace('_', ' ').title()}...")
                    result = module_handlers[module]["function"](url)
                    scan_results[module] = result
                    module_handlers[module]["display"](result)

            #full scan output
            if full_scan:
                assessment = generate_assessment(scan_results)
                display_assessment(assessment)
                recommendations = generate_recommendations(assessment)
                display_recommendations(recommendations)
                report = generate_report(
                    scan_results,
                    assessment,
                    recommendations,
                    url,
                )
                display_report(report)

            #muliple chosie output
            elif len(selected_modules) > 1:
                choice = input("\nGenerate Security Assessment? (Y/N): ").strip().lower()
                if choice == "y":
                    assessment = generate_assessment(scan_results)
                    display_assessment(assessment)
                choice = input("\nGenerate Security Recommendations? (Y/N): ").strip().lower()
                if choice == "y":
                    recommendations = generate_recommendations(assessment)
                    display_recommendations(recommendations)
                choice = input("\nGenerate Security Report? (Y/N): ").strip().lower()
                if choice == "y":
                    report = generate_report(
                    scan_results,
                    assessment,
                    recommendations,
                    url,
                    )
                display_report(report)
            input("\nPress Enter to continue...")

        case "2":
            previous_reports()
        
        case "3":
            about()
        
        case "4":
            print("\nThank you for using Web Security Assessment Tool.")
            print("Goodbye!")
            break
        
        case _:
            print("\nInvalid choice. Please try again.")
            input("Press Enter to continue...")