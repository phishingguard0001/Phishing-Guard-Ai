import re
import socket
import ssl
from urllib.parse import urlparse

def extract_features(url):
    features = {}

    parsed = urlparse(url)
    hostname = parsed.netloc

    # 1. having_IP_Address
    try:
        socket.inet_aton(hostname)
        features["having_IP_Address"] = 1
    except:
        features["having_IP_Address"] = 0

    # 2. URL_Length
    features["URL_Length"] = len(url)

    # 3. Shortining_Service
    shortening_services = ["bit.ly", "goo.gl", "tinyurl", "t.co"]
    features["Shortining_Service"] = 1 if any(s in url for s in shortening_services) else 0

    # 4. having_At_Symbol
    features["having_At_Symbol"] = 1 if "@" in url else 0

    # 5. double_slash_redirecting
    features["double_slash_redirecting"] = 1 if "//" in url[8:] else 0

    # 6. Prefix_Suffix
    features["Prefix_Suffix"] = 1 if "-" in hostname else 0

    # 7. having_Sub_Domain
    features["having_Sub_Domain"] = hostname.count(".") - 1

    # 8. SSLfinal_State
    features["SSLfinal_State"] = 1 if url.startswith("https") else 0

    # 9. Domain_registeration_length (simplified)
    features["Domain_registeration_length"] = 0

    # 10. Favicon (not detectable easily)
    features["Favicon"] = 0

    # 11. port
    features["port"] = 1 if ":" in hostname else 0

    # 12. HTTPS_token
    features["HTTPS_token"] = 1 if "https" in hostname else 0

    # 13. Request_URL
    features["Request_URL"] = 0

    # 14. URL_of_Anchor
    features["URL_of_Anchor"] = 0

    # 15. Links_in_tags
    features["Links_in_tags"] = 0

    # 16. SFH
    features["SFH"] = 0

    # 17. Submitting_to_email
    features["Submitting_to_email"] = 0

    # 18. Abnormal_URL
    features["Abnormal_URL"] = 0

    # 19. Redirect
    features["Redirect"] = 0

    # 20. on_mouseover
    features["on_mouseover"] = 0

    # 21. RightClick
    features["RightClick"] = 0

    # 22. popUpWidnow
    features["popUpWidnow"] = 0

    # 23. Iframe
    features["Iframe"] = 0

    # 24. age_of_domain
    features["age_of_domain"] = 0

    # 25. DNSRecord
    features["DNSRecord"] = 0

    # 26. web_traffic
    features["web_traffic"] = 0

    # 27. Page_Rank
    features["Page_Rank"] = 0

    # 28. Google_Index
    features["Google_Index"] = 0

    # 29. Links_pointing_to_page
    features["Links_pointing_to_page"] = 0

    # 30. Statistical_report
    features["Statistical_report"] = 0

    return features