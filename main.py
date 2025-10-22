import platform
import sys, os, time
from random import random
import pyautogui
import datetime


sleeptime = 30  # check idle time every 30 seconds
temp_idle_value = 60 # seconds threshold

def get_idle_time():
    system = platform.system()

    if system == "Darwin":
        cmd = "ioreg -c IOHIDSystem | perl -ane 'if (/Idle/) {$idle=(pop @F)/1000000000; print $idle}'"
        result = os.popen(cmd)  # use popen instead of os.system to open a perl script
        output = result.read()
        idle_time = int(output.split(".")[0])

    elif system == "Linux":
        with open("/proc/uptime", "r") as f:
            uptime = float(f.readline().split()[0])
        idle_time = int(uptime - os.times()[4])  # time since last user input

    elif system == "Windows":
        import ctypes

        class LASTINPUTINFO(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_uint),
                        ("dwTime", ctypes.c_uint)]

        lii = LASTINPUTINFO()
        lii.cbSize = ctypes.sizeof(LASTINPUTINFO)
        ctypes.windll.user32.GetLastInputInfo(ctypes.byref(lii))
        millis = ctypes.windll.kernel32.GetTickCount() - lii.dwTime
        idle_time = int(millis / 1000)

    else:
        print("Unsuported OS:", system)

    return idle_time

def main_loop():
    i = 0
    while 1:
        i = i + 1
        time.sleep(sleeptime)
        temp_idle = get_idle_time()
        message = "{:08d}".format(i) + " Current idle time: " + str(temp_idle)

        if temp_idle > temp_idle_value:
            x = random() * 1000
            y = random() * 1000
            message = message + " - Idle time > " + str(temp_idle_value) + " Moving to: " + str(x).split(".")[0] + "," + str(y).split(".")[0]
            pyautogui.move(x, y)

        print(str(datetime.datetime.now()) + " " + message)


if __name__ == '__main__':

    try:
        status = 0
        main_loop()
    except KeyboardInterrupt:  # control+c in mac
        print('stop')
    sys.exit(status)


