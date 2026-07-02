USB Port Controller
A lightweight Windows desktop utility engineered to dynamically toggle the status of USB storage devices. By programmatically modifying local Windows Registry configurations through a clean Graphical User Interface (GUI), this application provides an efficient approach to device management and endpoint security configuration.

🚀 Features
Registry-Level Control: Directly manipulates the USBSTOR service start parameters (3 for Enabled, 4 for Disabled).

Intuitive GUI: Built completely using Python's Native Tkinter framework for a lightweight, dependency-free interface.

Robust Error Handling: Features proactive exception handling to intercept PermissionError when administrative privileges are missing.

🛠️ Tech Stack & Concepts
Language: Python 3.x

GUI Framework: Tkinter

Windows Registry API: winreg (Native standard library)

Security Concepts: Endpoint Hardening, Administrative Access Control, Registry Permissions

📦 Prerequisites & Installation
Since this project utilizes Python's standard built-in libraries (tkinter and winreg), there are no external dependencies to install via pip.

Clone this repository:

Bash
git clone https://github.com/tejovanthp/usb-port-control.git
cd usb-port-control
Ensure you are on a Windows Operating System (as the application relies heavily on the Windows Registry structure).

🚦 How to Run
⚠️ Important: Because this application modifies critical system services inside HKEY_LOCAL_MACHINE (HKLM), it must be executed with administrative privileges.

Running via Command Prompt / PowerShell:
Open up an Administrative Command Prompt or PowerShell window (Right-click -> Run as Administrator).

Execute the script:

Bash
python usb_project.py
Running via compiled IDE:
Ensure your development environment or terminal emulator is explicitly running with Administrator access rights.

🔍 How it Works Under the Hood
The application interfaces directly with the Windows Registry path:
HKLM\SYSTEM\CurrentControlSet\Services\USBSTOR

When a button is pressed, the application updates the "Start" REG_DWORD configuration key:

Value 3: Sets the service to start dynamically when a USB device is discovered (Ports Enabled).

Value 4: Instructs the kernel to completely disable the driver initialization sequence (Ports Disabled).
