
def classify_risk(port, status):
    if status == "Unknown":
        return "Unknown", "Port has not been scanned"

    if status != "Open":
        return "Low", "No successful connection detected"

    risks = {
        21: ("High", "FTP may transmit unencrypted data"),
        22: ("Medium", "Review SSH access restrictions"),
        23: ("High", "Telnet uses unencrypted communication"),
        80: ("Medium", "HTTP may transmit unencrypted data"),
        443: ("Low", "Verify HTTPS configuration"),
        3306: ("High", "Review database access restrictions"),
        3389: ("High", "Review remote desktop access"),
        8080: ("Medium", "Review alternate web service")
    }

    return risks.get(
        port, ("Unknown", "Service requires investigation")
    )
