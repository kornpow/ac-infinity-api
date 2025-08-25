import requests
import os
from dotenv import load_dotenv

load_dotenv() # take environment variables from .env

class ACInfinityClient:
    """A synchronous client for the AC Infinity API."""

    def __init__(self, email, password):
        self._host = "https://www.acinfinityserver.com"
        self._email = email
        self._password = password
        self._user_id = None

    def __create_headers(self, use_auth_token=False):
        headers = {
            "User-Agent": "ACController/1.8.2 (com.acinfinity.humiture; build:489; iOS 16.5.1) Alamofire/5.4.4",
            "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        }
        if use_auth_token and self._user_id:
            headers["token"] = self._user_id
        return headers

    def __post(self, path, payload):
        headers = self.__create_headers(use_auth_token=path!="/api/user/appUserLogin")
        try:
            response = requests.post(f"{self._host}{path}", data=payload, headers=headers)
            response.raise_for_status()
            json_response = response.json()
            if json_response.get("code") != 200:
                raise Exception(f"API request failed with code {json_response.get('code')}: {json_response.get('msg')}")
            return json_response
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")
            print(f"Response body: {response.text}")
        except requests.exceptions.RequestException as req_err:
            print(f"An error occurred: {req_err}")
        return None

    def login(self):
        """Logs in to the AC Infinity API and stores the user ID."""
        print("Attempting to log in...")
        # AC Infinity API truncates passwords to 25 characters.
        normalized_password = self._password[:25]
        payload = {
            "appEmail": self._email,
            "appPasswordl": normalized_password
        }
        response = self.__post("/api/user/appUserLogin", payload)
        if response and response.get("data") and response["data"].get("appId"):
            self._user_id = response["data"]["appId"]
            print("Login successful.")
        else:
            raise Exception("Login failed. Could not retrieve user ID.")

    def get_devices_list_all(self):
        """Fetches the list of all devices associated with the account."""
        if not self._user_id:
            raise Exception("You must be logged in to get the device list.")
        print("Fetching device list...")
        payload = {"userId": self._user_id}
        response = self.__post("/api/user/devInfoListAll", payload)
        if response and response.get("data"):
            return response["data"]
        else:
            print("Failed to retrieve device list.")
            return None
