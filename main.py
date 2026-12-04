import threading

import requests
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.metrics import dp
from kivymd.app import MDApp
from kivymd.uix.datatables import MDDataTable
from loguru import logger
from requests.exceptions import RequestException
from scapy.all import ARP, Ether, conf, srp
from scapy.error import Scapy_Exception

logger.add("scanner_debug.log", rotation="500MB")

# Define the KivyUI layout
KV = """
MDScreen:

    MDBoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(20)

        MDLabel:
            text: "Network Security Scanner"
            halign: "center"
            font_style: "Headline"
            adaptive_height: True
            theme_text_color: "Custom"
            text_color: 1, 1, 1, 1

        MDBoxLayout:
            orientation: "horizontal"
            adaptive_height: True
            spacing: dp(10)
            
            MDTextField:
                id: target_input
                hint_text: "Target IP Range"
                text: "192.168.1.0/24"
                mode: "outlined"
                helper_text: "Example: 192.168.1.0/24"
                helper_text_mode: "on_focus"

            MDButton:
                id: scan_button
                style: "filled"
                on_release: app.start_scan_process()
                pos_hint: {"center_y": .5}

                MDButtonText:
                    text: "START SCAN"

        MDAnchorLayout:
            id: table_container
"""

class NetworkScannerApp(MDApp):
    """Provide a graphical network scanning application."""

    def build(self):
        """Build and configure the application user interface."""

        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Cyan"

        screen = Builder.load_string(KV)

        # Initialise the Data Table
        self.data_table = MDDataTable(
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            size_hint=(1, 1),
            use_pagination=True,
            column_data=[
                ("No.", dp(30)),
                ("IP Address", dp(40)),
                ("MAC Address", dp(60)),
                ("Manufacturer", dp(50)),
                ("Status", dp(30)),
            ],
        )

        screen.ids.table_container.add_widget(self.data_table)
        return screen

    def get_vendor(self, mac):
        """Pings an API to find the manufacturer of a MAC address"""

        try:
            url = f"https://api.macvendors.com/{mac}"
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                return response.text
            return "Unknown"
        except (RequestException) as e:
            logger.warning(f"Failed to fetch vendor for {mac}: {e}")
            return "Unknown"

    # THREADING BRIDGE
    def start_scan_process(self):
        """
        Start the scanning workflow by initialising state,
        triggering the scan, and managing its lifecycle.
        """

        target_ip = self.root.ids.target_input.text
        logger.info(f"Initiating scan on range: {target_ip}")

        # Disable button and clear old data
        self.root.ids.scan_button.disabled = True
        self.data_table.row_data = []

        # Launch the background thread
        threading.Thread(
            target=self.run_network_scan, args=(target_ip,), daemon=True
        ).start()

    # THE BRAIN (SCAPY)
    def run_network_scan(self, ip_range):
        """Scan the specified IP range and return discovered network devices."""

        try:
            # AUTO-DETECT INTERFACE: Force Scapy to use the gateway path (Wi-Fi 2)
            # This prevents the 'hanging' issue on Windows
            conf.iface = conf.route.route("192.168.1.1")[0]
            logger.info(f"Using network Interface: {conf.iface}")

            # Build Packet
            arp = ARP(pdst=ip_range)
            ether = Ether(dst="ff:ff:ff:ff:ff:ff")
            packet = ether / arp

            # Send/Receive
            logger.info("Sending ARP Requests...")
            result = srp(packet, timeout=3, iface=conf.iface, verbose=False)[0]

            discovered_devices = []
            for i, (sent, received) in enumerate(result, 1):
                ip = received.psrc
                mac = received.hwsrc

                # Vendor look up
                print(f"Identyfing {mac}..")
                vendor = self.get_vendor(mac)

                # Format for the table
                discovered_devices.append((str(i), ip, mac, vendor, "Online"))

            logger.success(f"Scan Finished. Found {len(discovered_devices)} devices.")

            # Send back to UI Thread
            Clock.schedule_once(lambda dt: self.update_results(discovered_devices))

        except (
            OSError, 
            PermissionError, 
            Scapy_Exception, 
            IndexError, 
            ValueError
            ) as e:
            logger.error(f"Scan failed: {e}")
            Clock.schedule_once(lambda dt: self.update_results([]))

    def update_results(self, devices):
        """
        Update the UI table with the scanned devices
        and re-enable the scan button.
        """

        # This part updates the actual table in the UI
        self.data_table.row_data = devices
        self.root.ids.scan_button.disabled = False


if __name__ == "__main__":
    NetworkScannerApp().run()
