import os
from ac_infinity_client import ACInfinityClient

def print_device_summary(devices):
    """Prints a human-readable summary of the devices found."""
    print(f"\n--- Found {len(devices)} Device(s) ---")
    for i, device in enumerate(devices, 1):
        device_info = device.get("deviceInfo", {})
        print(f"\nDevice {i}:")
        print(f"  Name: {device.get('devName')}")
        print(f"  ID: {device.get('devId')}")
        print(f"  Type: {device.get('devType')}")
        print(f"  MAC Address: {device.get('devMacAddr')}")
        print(f"  Firmware: {device.get('firmwareVersion')}")
        print(f"  Hardware: {device.get('hardwareVersion')}")
        if 'ports' in device_info and device_info['ports']:
            print(f"  Ports ({len(device_info['ports'])}):")
            for port in device_info['ports']:
                port_name = port.get('portName', f"Port {port.get('port')}")
                online_status = "Online" if port.get('online') == 1 else "Offline"
                print(f"    - {port_name}: {online_status}")
    print("\n-------------------------")

if __name__ == "__main__":
    USERNAME = os.environ.get("AC_INFINITY_USERNAME")
    PASSWORD = os.environ.get("AC_INFINITY_PASSWORD")

    if not USERNAME or not PASSWORD:
        print("Please ensure your .env file has AC_INFINITY_USERNAME and AC_INFINITY_PASSWORD set.")
    else:
        try:
            client = ACInfinityClient(email=USERNAME, password=PASSWORD)
            client.login()
            devices = client.get_devices_list_all()
            if devices:
                print_device_summary(devices)
        except Exception as e:
            print(f"An error occurred: {e}")
