import tkinter as tk
from tkinter import messagebox
import winreg

def set_usb_status(status):
    """
    Modifies the Registry key to enable or disable USB storage.
    3 = Enabled, 4 = Disabled
    """
    registry_path = r"SYSTEM\CurrentControlSet\Services\USBSTOR"
    
    try:
        # Open the registry key with write access
        reg_key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, registry_path, 0, winreg.KEY_SET_VALUE)
        # Set the 'Start' value
        winreg.SetValueEx(reg_key, "Start", 0, winreg.REG_DWORD, status)
        winreg.CloseKey(reg_key)
        
        mode = "Enabled" if status == 3 else "Disabled"
        messagebox.showinfo("Success", f"USB Ports have been {mode}.\nRestart may be required.")
        
    except PermissionError:
        messagebox.showerror("Error", "Permission Denied! Please run as Administrator.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# --- GUI Setup ---
root = tk.Tk()
root.title("USB Port Controller")
root.geometry("300x200")

label = tk.Label(root, text="Windows USB Control", font=("Arial", 12, "bold"), pady=20)
label.pack()

btn_enable = tk.Button(root, text="Enable USB Ports", bg="green", fg="white", 
                       width=20, command=lambda: set_usb_status(3))
btn_enable.pack(pady=5)

btn_disable = tk.Button(root, text="Disable USB Ports", bg="red", fg="white", 
                        width=20, command=lambda: set_usb_status(4))
btn_disable.pack(pady=5)

root.mainloop()