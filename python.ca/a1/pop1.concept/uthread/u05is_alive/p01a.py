import threading
import time

count=0

def show(start=0, stop=0, step=1, threadName=None):
    global count
    for i in range(start, stop + 1, step):
        time.sleep(2)
        print(f"\nThread name: {threadName} = {i}", end="")
        count += 1


th1=threading.Thread(target=show, args=(10, 50, 10, "th1",), name="th1")
th2=threading.Thread(target=show, args=(100, 500, 100, "th2",), name="th2")
th3=threading.Thread(target=show, args=(1000, 5000, 1000, "th3",), name="th3")

th1.start()
th2.start()
th3.start()

while count != 15:
    time.sleep(2)
    print(f"\n{time.ctime()} : {th1.name} is alive {th1.is_alive()}", end="")
    print(f"\n{time.ctime()} : {th2.name} is alive {th2.is_alive()}", end="")
    print(f"\n{time.ctime()} : {th3.name} is alive {th3.is_alive()}", end="")



'''
output
-----
Python 3.13.11 (tags/v3.13.11:6278944, Dec  5 2025, 16:26:58) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

======= RESTART: C:/python.ca/a1/pop1.concept/uthread/u05is_alive/p01a.py ======

Thread name: th1 = 10
Fri Jan  2 10:31:43 2026 : th1 is alive True
Thread name: th2 = 100
Thread name: th3 = 1000
Fri Jan  2 10:31:43 2026 : th2 is alive True
Fri Jan  2 10:31:43 2026 : th3 is alive True
Thread name: th1 = 20
Thread name: th2 = 200
Thread name: th3 = 2000
Fri Jan  2 10:31:45 2026 : th1 is alive True
Fri Jan  2 10:31:45 2026 : th2 is alive True
Fri Jan  2 10:31:45 2026 : th3 is alive True
Thread name: th1 = 30
Thread name: th2 = 300
Thread name: th3 = 3000
Fri Jan  2 10:31:47 2026 : th1 is alive True
Fri Jan  2 10:31:47 2026 : th2 is alive True
Fri Jan  2 10:31:47 2026 : th3 is alive True
Thread name: th1 = 40
Thread name: th2 = 400
Thread name: th3 = 4000
Fri Jan  2 10:31:49 2026 : th1 is alive True
Fri Jan  2 10:31:49 2026 : th2 is alive True
Fri Jan  2 10:31:49 2026 : th3 is alive True
Thread name: th1 = 50
Thread name: th2 = 500
Thread name: th3 = 5000
Fri Jan  2 10:31:51 2026 : th1 is alive False
Fri Jan  2 10:31:51 2026 : th2 is alive False
Fri Jan  2 10:31:51 2026 : th3 is alive False
'''
