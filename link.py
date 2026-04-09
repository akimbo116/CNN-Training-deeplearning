import pandas as pd

url = "youtube.com"

new_data = pd.DataFrame([{
    "having_IP_Address": 0,                 # 0 = tidak ada IP, 1 = ada
    "URL_Length": len(url),
    "Shortining_Service": 0,                # 1 jika bit.ly/tinyurl dsb.
    "having_At_Symbol": 1 if "@" in url else 0,
    "double_slash_redirecting": 1 if url.count("//") > 1 else 0,
    "Prefix_Suffix": 1 if "-" in url else 0,
    "having_Sub_Domain": url.count("."),
    "SSLfinal_State": 1,                    # misalnya 1 kalau HTTPS valid
    "Domain_registeration_length": 1,       # contoh placeholder
    "Favicon": 1,
    "port": 0,
    "HTTPS_token": 0,
    "Request_URL": 1,
    "URL_of_Anchor": 1,
    "Links_in_tags": 1,
    "SFH": 1,
    "Submitting_to_email": 0,
    "Abnormal_URL": 0,
    "Redirect": 0,
    "on_mouseover": 0,
    "RightClick": 0,
    "popUpWidnow": 0,
    "Iframe": 0,
    "age_of_domain": 1,
    "DNSRecord": 1,
    "web_traffic": 1,
    "Page_Rank": 0,
    "Google_Index": 1,
    "Links_pointing_to_page": 1,
    "Statistical_report": 0
}])

new_data.to_csv("uji_phishing.csv", index=False)
