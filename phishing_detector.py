import requests

def check_url(url):
    try:
        response = requests.get(url, timeout=5)  # timeout avoids hanging
        if response.status_code == 200:
            print(f"✅ URL is reachable: {url}")
        else:
            print(f"⚠ URL responded with status code {response.status_code}: {url}")
    except requests.exceptions.MissingSchema:
        print(f"❌ Invalid URL format: {url}")
    except requests.exceptions.ConnectionError:
        print(f"❌ URL is unreachable: {url}")
    except requests.exceptions.Timeout:
        print(f"❌ URL request timed out: {url}")
    except requests.exceptions.RequestException as e:
        print(f"❌ An error occurred: {e}")

def main():
    while True:
        url = input("Enter a URL (or type 'exit' to quit): ").strip()
        if url.lower() == 'exit':
            print("Exiting URL checker. Goodbye!")
            break
        check_url(url)

if __name__ == "__main__":
    main()


