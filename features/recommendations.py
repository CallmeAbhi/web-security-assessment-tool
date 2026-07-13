def generate_recommendations(assessment: dict) -> dict:

    observations = assessment["observations"]

    recommendations = []

    recommendation_map = {
    # availability_checker
    "Website is not reachable":
        "💡Ensure the web server is online and accessible.",
    #dns_look_up
    "DNS resolution failed":
        "💡Verify the DNS configuration and ensure the domain resolves correctly.",
    #https_verifier
    "Website is using HTTP":
        "💡Enable HTTPS using a valid SSL/TLS certificate.",
    #port_21
    "FTP service":
        "💡Disable FTP if it is not required or replace it with SFTP.",
    #port_23
    "Telnet service":
        "💡Replace Telnet with SSH for secure remote administration.",
    #port_3306
    "MySQL service":
        "💡Restrict MySQL access to trusted hosts only.",
    #port_3389
    "Remote Desktop service":
        "💡Restrict Remote Desktop access using firewall rules or VPN.",
    #header_analysis
    "Strict-Transport-Security header is missing":
        "💡Enable the Strict-Transport-Security (HSTS) header.",
    "X-Frame-Options header is missing":
        "💡Enable the X-Frame-Options header to prevent clickjacking attacks.",
    "X-Content-Type-Options header is missing":
        "💡Enable the X-Content-Type-Options header to prevent MIME-type sniffing."
}
    
    for observation in observations:
        for keyword, recommendation in recommendation_map.items():
            if keyword in observation:
                recommendations.append(recommendation)
    recommendations = list(dict.fromkeys(recommendations))
    if not recommendations:
        recommendations.append("No security recommendations. The assessed modules did not reveal any issues.")
    return {
        "recommendations": recommendations,
        "error": None,
    }