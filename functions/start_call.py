# start a call

import requests, json, os
from dotenv import load_dotenv



load_dotenv()
CG_API_KEY = os.getenv("CG_API_KEY")


api_url = 'https://callapi.callgear.com/v4.0'

def start_call():
    request_data = {
        "jsonrpc": "2.0",
        "method": "start.employee_call",
        "id": "req1",
        "params": {
            "access_token": CG_API_KEY,
            "first_call": "employee",
            "show_virtual_phone_number": False,
            "virtual_phone_number": "97128160528",
            "direction": "out",
            "contact": "971509267545",
            "employee": {
                "id": 814380
            }
        }
    }

    try:
        response = requests.post(api_url, json=request_data)
        print("Status Code:", response.status_code)
        response.raise_for_status()
        data = response.json()
        print("Response JSON:", json.dumps(data, indent=2))
        return True

    except requests.exceptions.RequestException as e:
        print(f"Error during request: {e}")
        return False


    except Exception as e:
        print(e)
        return False


if __name__ == "__main__":
    start_call()
