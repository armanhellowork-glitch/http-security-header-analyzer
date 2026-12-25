import argparse
import requests
import time
from urllib.parse import urlparse




def normalize_url(url):
    """Validate and normalize the target URL."""

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not parsed_url.hostname:
        raise ValueError("Invalid URL. Please enter a valid website.")

    return url


def fetch_headers(url):
    """Send an HTTP request and retrieve response headers."""

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            stream=True
        )

        headers = dict(response.headers)
        status_code = response.status_code
        final_url = response.url

        response.close()

        return {
            "status_code": status_code,
            "final_url": final_url,
            "headers": headers
        }

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
        return None



SECURITY_HEADERS = {
    "Content-Security-Policy": "Helps prevent XSS and content injection.",
    "Strict-Transport-Security": "Enforces HTTPS connections.",
    "X-Frame-Options": "Helps prevent clickjacking.",
    "X-Content-Type-Options": "Prevents MIME type sniffing.",
    "Referrer-Policy": "Controls referrer information sharing."
}


def analyze_security_headers(headers):
    """Check which security headers are present or missing."""

    results = {}

    for header, description in SECURITY_HEADERS.items():

        if header in headers:
            results[header] = {
                "status": "PRESENT",
                "description": description,
                "value": headers[header]
            }

        else:
            results[header] = {
                "status": "MISSING",
                "description": description,
                "value": None
            }

    return results



def calculate_security_score(results):
    """Calculate a simple security header score."""

    total_headers = len(results)

    present_headers = sum(
        1 for details in results.values()
        if details["status"] == "PRESENT"
    )

    score = (present_headers / total_headers) * 100

    return present_headers, total_headers, score



if __name__ == "__main__":

    target = input("Enter website URL: ")

    try:
        target = normalize_url(target)

        print("\nConnecting to website...")

        result = fetch_headers(target)

        if result:
            print("\nHTTP Status:", result["status_code"])
            print("Final URL:", result["final_url"])

            print("\nHTTP RESPONSE HEADERS")

            for name, value in result["headers"].items():
                print(f"{name}: {value}")

                security_results = analyze_security_headers(
                result["headers"]
            )
            present, total, score = calculate_security_score(
                security_results
            )

            print(f"\nSecurity Score: {score:.0f}%")
            print(f"Headers present: {present}/{total}")

            print("\nSECURITY HEADER ASSESSMENT")
            print("=" * 40)

            for header, details in security_results.items():

                print(f"\n[{details['status']}] {header}")
                print(f"Description: {details['description']}")

                if details["value"]:
                    print(f"Value: {details['value']}")

    except ValueError as error:
        print(f"Invalid URL: {error}")
