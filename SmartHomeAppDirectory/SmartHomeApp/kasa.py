# test_kasa.py - run with: python3 test_kasa.py
import asyncio
from kasa import Discover, Device
import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("TPLINK_USERNAME")
PASSWORD = os.getenv("TPLINK_PASSWORD")

async def test():
    print(f"Using credentials: {USERNAME}")
    print("=" * 40)

    # Test 1: Discovery
    print("\n[1] Attempting discovery (10s timeout)...")
    try:
        devices = await asyncio.wait_for(
            Discover.discover(username=USERNAME, password=PASSWORD),
            timeout=10
        )
        if not devices:
            print("  No devices found via broadcast.")
            print("  Try setting your subnet manually below.")
        else:
            for ip, dev in devices.items():
                await dev.update()
                print(f"  Found: {dev.alias} at {ip} | On: {dev.is_on}")
    except asyncio.TimeoutError:
        print("  Discovery timed out.")

    # Test 2: Direct connect by IP (edit this IP!)
    TARGET_IP = "192.168.1.XXX"  # <-- replace with your plug's IP
    print(f"\n[2] Trying direct connect to {TARGET_IP}...")
    try:
        dev = await asyncio.wait_for(
            Device.connect(host=TARGET_IP, username=USERNAME, password=PASSWORD),
            timeout=8
        )
        await dev.update()
        print(f"  Connected! Alias: {dev.alias} | On: {dev.is_on}")
        await dev.disconnect()
    except asyncio.TimeoutError:
        print("  Direct connect timed out - wrong IP or firewall issue")
    except Exception as e:
        print(f"  Direct connect failed: {e}")

asyncio.run(test())