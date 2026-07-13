from datetime import datetime
import os
from urllib.parse import urlparse

def generate_report(scan_results: dict, assessment: dict, recommendations: dict) -> dict:
    reports_folder = "reports"
    os.makedirs(reports_folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    hostname = urlparse(scan_results["availability"]["url"]).hostname
    filename = f"report_{hostname}_{timestamp}.txt"
    filepath = os.path.join(
        reports_folder,
        filename
    )
    with open(filepath, "w", encoding="utf-8") as report:
        report.write("=" * 60 + "\n")
        report.write(f"{'WEB SECURITY ASSESSMENT REPORT':^60}\n")
        report.write("=" * 60 + "\n\n")
        report.write(f"Generated On : {datetime.now().strftime('%d %B %Y %H:%M:%S')}\n")
        if "availability" in scan_results:
            report.write(f"Website      : {scan_results['availability']['url']}\n")
        report.write("\n")

        # =====================================================
        # Scan Results
        # =====================================================

        report.write("=" * 60 + "\n")
        report.write("SCAN RESULTS\n")
        report.write("=" * 60 + "\n\n")
        # Website Availability
        if "availability" in scan_results:
            availability = scan_results["availability"]
            report.write("[Website Availability]\n")
            report.write(f"Reachable     : {availability['reachable']}\n")
            report.write(f"Status Code   : {availability['status_code']} {availability['status_message']}\n")
            report.write(f"Response Time : {availability['response_time']} seconds\n\n")

        # DNS Lookup
        if "dns_lookup" in scan_results:
            dns = scan_results["dns_lookup"]
            report.write("[DNS Lookup]\n")
            report.write(f"Domain        : {dns['domain']}\n")
            report.write(f"Hostname      : {dns['hostname']}\n")
            report.write(f"IP Address    : {dns['ip_address']}\n\n")

        # HTTPS Verification
        if "https_check" in scan_results:
            https = scan_results["https_check"]
            report.write("[HTTPS Verification]\n")
            report.write(f"Protocol      : {https['protocol']}\n")
            report.write(f"Secure        : {https['secure']}\n\n")

        # Port Scanner
        if "port_scanner" in scan_results:
            ports = scan_results["port_scanner"]
            report.write("[Port Scanner]\n")
            if ports["open_ports"]:
                for port in ports["open_ports"]:
                    report.write(f"{port['port']} - {port['service']}\n")
            else:
                report.write("No common open ports detected.\n")
            report.write("\n")

        # Header Analysis
        if "header_analysis" in scan_results:
            headers = scan_results["header_analysis"]
            report.write("[Header Analysis]\n")
            report.write(f"Server                         : {headers['server']}\n")
            report.write(f"Content-Type                   : {headers['content_type']}\n")
            report.write(f"Strict-Transport-Security      : {headers['strict_transport_security']}\n")
            report.write(f"X-Frame-Options                : {headers['x_frame_options']}\n")
            report.write(f"X-Content-Type-Options         : {headers['x_content_type_options']}\n\n")

        # =====================================================
        # Assessment
        # =====================================================

        report.write("=" * 60 + "\n")
        report.write("SECURITY ASSESSMENT\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Overall Rating : {assessment['rating']}\n")
        report.write(f"Issues Found   : {assessment['issues_found']}\n\n")
        
        report.write("Observations:\n")
        for observation in assessment["observations"]:
            report.write(f"- {observation}\n")
        report.write("\n")

        # =====================================================
        # Recommendations
        # =====================================================
        report.write("=" * 60 + "\n")
        report.write("SECURITY RECOMMENDATIONS\n")
        report.write("=" * 60 + "\n\n")

        for recommendation in recommendations["recommendations"]:
            report.write(f"- {recommendation}\n")
        report.write("\n")
        report.write("=" * 60 + "\n")
        report.write("End of Report\n")
        report.write("=" * 60 + "\n")
    
    return {
    "filename": filename,
    "filepath": filepath,
    "error": None,
}