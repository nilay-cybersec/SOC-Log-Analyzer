import streamlit as st

from analyzer import analyze_logs

st.title("SOC Log Analyzer")

uploaded_file = st.file_uploader("Upload Log File")

if uploaded_file:

    log_text = uploaded_file.read().decode("utf-8")

    result = analyze_logs(log_text)

    st.subheader("Failed Login Attempts")

    for ip, count in result["failed_logins"].items():

        st.write(f"{ip} -> {count} failed attempts")

    st.subheader("Suspicious IPs")

    for ip in result["suspicious_ips"]:

        st.error(ip)
