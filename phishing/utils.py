import re

def extract_features(url):
    features = []

    # 1.url length
    features.append(len(url)) 

    # 2. having @ symbol
    features.append(1 if "@" in url else 0)

    # 3. double slash redirect
    features.append(1 if "//" in url[7:] else 0)

    #4. hyphen(-)
    features.append(1 if "-" in url else 0)

    #5.subdomain count
    features.append(url.count("."))

    #6. https
    features.append(1 if url.startswith("https") else 0)

    #7. https token in domain (like http inside https url)
    features.append(1 if "https" in url[8:] else 0)

    #8. url shortener
    shorteners = ["bit.ly", "tinyurl", "goo.gl"]
    features.append(1 if any(s in url for s in shorteners) else 0)

    #9. links pointing to page (approximation)
    features.append(url.count("http"))

    #10. stastical report (fake logic for now)
    suspecious_words =["login", "secure", "bank", "verify"]
    features.append(1 if any(word in url for word in suspecious_words) else 0)

    return features