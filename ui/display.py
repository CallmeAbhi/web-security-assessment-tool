from unittest import result


def display_availability(result: dict):
    print("\n============= Website Availability =============")
    print(f"URL           : {result['url']}")
    print(f"Reachable     : {'✓ Yes' if result['reachable'] else '✗ No'}")
    print(f"Status Code   : {result['status_code']} {result['status_message']}")
    print(f"Response Time : {result['response_time']} seconds")
    if result["error"]:
        print(f"Error     : {result['error']}")
    print("=" * 48)

def display_dns(result):
    print("\n============= DNS Lookup Result =============")
    print(f"Domain Name   : {result['domain']}")
    print(f"Hostname      : {result['hostname']}")
    print(f"IP Address    : {result['ip_address']}")
    if result["error"]:
        print(f"Error         : {result['error']}")
    print("=" * 48)

def display_https(result: dict):
    print("\n============= HTTPS Verification =============")
    print(f"Final URL     : {result['url']}")
    print(f"Protocol      : {result['protocol']}")
    print(f"Secure        : {'✓ Yes' if result['secure'] else '✗ No'}")
    if result["error"]:
        print(f"Error         : {result['error']}")
    print("=" * 48)

def display_ports(result: dict):
    print("\n============= Port Scan =============\n")
    if result["error"]:
        print(f"Error       : {result['error']}")
        print("=" * 48)
        return
    print(f"Host         : {result['hostname']}")
    print(f"IP Address   : {result['ip_address']}\n")
    if result["open_ports"]:
        print("Open Ports")
        print("-" * 48)
        for port in result["open_ports"]:
            print(f"{port['port']:<8} {port['service']}")
        print("-" * 48)
        print(f"Total Open Ports : {len(result['open_ports'])}")
    else:
        print("No common open ports detected.")
    print("="*48)

def display_header_analysis(result: dict):
    print("\n============= Header Analysis =============")
    print(f"URL           : {result['url']}")
    print(f"Status Code   : {result['status_code']}")
    print(f"Server        : {result['server']}")
    print(f"Content-Type  : {result['content_type']}")
    print(f"Strict-Transport-Security: {result['strict_transport_security']}")
    print(f"X-Frame-Options: {result['x_frame_options']}")
    print(f"X-Content-Type-Options: {result['x_content_type_options']}")
    if result["error"]:
        print(f"Error         : {result['error']}")
    print("=" * 48)

def display_assessment(result: dict):
    print("\n============= Security Assessment =============\n")
    if result["error"]:
        print(f"Error : {result['error']}")
        print("=" * 48)
        return
    print("Observations")
    print("-" * 48)
    for observation in result["observations"]:
        print(f"- {observation}")
    print("="*48)
    print(f"\nOverall Rating : {result['rating']}")
    print(f"Issues Found   : {result['issues_found']}")
    print("=" * 48)

def display_recommendations (result: dict):
    print("\n============= Security Recommendations =============\n")
    if result["error"]:
        print(f"Error : {result['error']}")
        print("=" * 48)
        return
    for index, recommendation in enumerate(result["recommendations"], start=1):
        print(f"{index}. {recommendation}")
    print("=" * 48)

def display_report(result: dict):
    print("\n============= Report Generator =============")
    if result["error"]:
        print(f"Error : {result['error']}")
    else:
        print("💾 Report generated successfully.")
        print(f"Filename : {result['filename']}")
        print(f"Location : {result['filepath']}")
    print("=" * 48)