import json
import string
import random
import os
from urllib.parse import urlparse


class URLShortener:
    def __init__(self, data_file="urls.json"):
        self.data_file = data_file
        self.urls = self.load_urls()

    def load_urls(self):
        # load data from file if it exists
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    return json.load(f)
            except:
                # if file is empty or corrupted
                return {}
        return {}

    def save_urls(self):
        # save current data to json file
        with open(self.data_file, "w") as f:
            json.dump(self.urls, f, indent=2)

    def generate_code(self, length=6):
        # generate random short code
        chars = string.ascii_letters + string.digits
        short_code = ""

        for _ in range(length):
            short_code += random.choice(chars)

        # regenerate if code already exists
        if short_code in self.urls:
            return self.generate_code(length)

        return short_code

    def is_valid_url(self, url):
        try:
            parsed = urlparse(url)
            return bool(parsed.netloc)
        except:
            return False

    def shorten_url(self, long_url):
        # add protocol if missing
        if not long_url.startswith(("http://", "https://")):
            long_url = "https://" + long_url

        # validate url
        if not self.is_valid_url(long_url):
            return None, "Invalid URL"

        # check for duplicate
        for code in self.urls:
            if self.urls[code] == long_url:
                return code, "URL already shortened"

        # create new short code
        code = self.generate_code()
        self.urls[code] = long_url
        self.save_urls()

        return code, "URL shortened successfully"

    def get_original_url(self, code):
        return self.urls.get(code)

    def get_all_urls(self):
        return self.urls

    def delete_url(self, code):
        if code in self.urls:
            del self.urls[code]
            self.save_urls()
            return True
        return False


def show_menu():
    print("\n" + "=" * 40)
    print("        URL Shortener Tool")
    print("=" * 40)
    print("1. Shorten a URL")
    print("2. Retrieve original URL")
    print("3. View all URLs")
    print("4. Delete a URL")
    print("5. Exit")
    print("=" * 40)


def main():
    shortener = URLShortener()
    print("Welcome!")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            url = input("Enter the URL: ").strip()

            if not url:
                print("URL cannot be empty")
                continue

            code, message = shortener.shorten_url(url)
            if code:
                print(f"\n{message}")
                print(f"Short code: {code}")
            else:
                print(f"\nError: {message}")

        elif choice == "2":
            code = input("Enter short code: ").strip()
            original = shortener.get_original_url(code)

            if original:
                print(f"\nOriginal URL: {original}")
            else:
                print("\nNo URL found for this code")

        elif choice == "3":
            data = shortener.get_all_urls()
            if data:
                print("\nSaved URLs:")
                for c, u in data.items():
                    print(f"{c} -> {u}")
            else:
                print("\nNo URLs stored yet")

        elif choice == "4":
            code = input("Enter code to delete: ").strip()
            if shortener.delete_url(code):
                print("URL removed successfully")
            else:
                print("Code not found")

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice, try again")


if __name__ == "__main__":
    main()