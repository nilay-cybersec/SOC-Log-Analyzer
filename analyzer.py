import re
from collections import Counter

def analyze_logs(log_text):

    failed_logins = []
    suspicious_ips = []

    lines = log_text.split('\n')

    for line in lines:

        if "Failed password" in line:
            ip = re.findall(r'[0-9]+(?:\.[0-9]+){3}', line)

            if ip:
                failed_logins.append(ip[0])

        if "Port scan" in line:
            ip = re.findall(r'[0-9]+(?:\.[0-9]+){3}', line)

            if ip:
                suspicious_ips.append(ip[0])

    failed_counter = Counter(failed_logins)

    return {
        "failed_logins": failed_counter,
        "suspicious_ips": suspicious_ips
    }

