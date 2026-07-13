def generate_assessment(scan_results: dict) -> dict:
    """
    Generate a comprehensive assessment based on the scan results.
    """
    observations = []
    issues = 0

    # Check website availability
    if "availability" in scan_results:
        availability = scan_results["availability"]
        if availability["error"]:
            observations.append("⚠ Website availability check failed.")
            issues += 1
        elif availability["reachable"]:
            observations.append("✓ Website is reachable.")
        else:
            observations.append("✗ Website is not reachable.")
            issues += 1
    
    # Check DNS resolution
    if "dns_lookup" in scan_results:
        dns_result = scan_results["dns_lookup"]
        if dns_result["error"]:
            observations.append("⚠ DNS resolution failed.")
            issues += 1
        elif dns_result["ip_address"]:
            observations.append("✓ DNS resolution completed successfully.")
    
    # Check HTTPS verification
    if "https_check" in scan_results:
        https = scan_results["https_check"]
        if https["error"]:
            observations.append("⚠ HTTPS verification failed.")
            issues += 1
        elif https["secure"]:
            observations.append("✓ Website uses HTTPS for secure connection")
        else:
            observations.append("✗ Website is using HTTP, not secure connection")
            issues += 1
    
    # Check open ports
    if "port_scanner" in scan_results:
        ports = scan_results["port_scanner"]
        if ports["error"]:
            observations.append("⚠ Port scanning failed.")
            issues += 1
        else:
            open_ports = ports["open_ports"]
            if not open_ports:
                observations.append("✓ No common open ports detected.")
            else:
                web_ports = 0
                for port in open_ports:
                    if port["port"] == 21:
                        observations.append("✗ FTP service (Port 21) is open.")
                        issues += 1
                    elif port["port"] == 23:
                        observations.append("✗ Telnet service (Port 23) is open.")
                        issues += 1
                    elif port["port"] == 3306:
                        observations.append("✗ MySQL service (Port 3306) is open.")
                        issues += 1
                    elif port["port"] == 3389:
                        observations.append("✗ Remote Desktop service (Port 3389) is open.")
                        issues += 1
                    elif port["port"] in (80, 443):
                        web_ports += 1
                if web_ports > 0:
                    observations.append("✓ Only standard web services are exposed.")

    # Check header analysis
    if "header_analysis" in scan_results:
        headers = scan_results["header_analysis"]
        if headers["error"]:
            observations.append("⚠ Header analysis failed.")
            issues += 1
        else:
            if headers["strict_transport_security"] == "Not Present":
                observations.append("✗ Strict-Transport-Security header is missing.")
                issues += 1
            if headers["x_frame_options"] == "Not Present":
                observations.append("✗ X-Frame-Options header is missing.")
                issues += 1
            if headers["x_content_type_options"] == "Not Present":
                observations.append("✗ X-Content-Type-Options header is missing.")
                issues += 1
            if (headers["strict_transport_security"] != "Not Present"
                and headers["x_frame_options"] != "Not Present"
                and headers["x_content_type_options"] != "Not Present"):
                observations.append("✓ Important security headers are present.")

    # Determine overall rating based on issues found
    if issues == 0:
        rating = "Excellent"
    elif issues in (1, 2):
        rating = "Good"
    elif issues == 3:
        rating = "Fair"
    else:
        rating = "Poor"
        
    return {
    "observations": observations,
    "issues_found": issues,
    "rating": rating,
    "error": None,
}