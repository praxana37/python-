import threading
import time

def show(start=0, stop=0, step=1):
    for i in range(start, stop + 1, step):
        time.sleep(2)
        print(f"\nThread name:{threading.current_thread().name} = {i}", end="")
        
th1=threading.Thread(target=show, args=(10, 50, 10,), name="th1")
th2=threading.Thread(target=show, args=(100, 500, 100,), name="th2")
th3=threading.Thread(target=show, args=(1000, 5000, 1000,), name="th3")

th1.start()
th2.start()
th3.start()

while th1.is_alive() or th2.is_alive() or th3.is_alive():
    time.sleep(2)
    print(f"\nThreads Info:\n{threading.enumerate()}", end="")

'''
output
-----
Thread name:th1 = 10
Thread name:th2 = 100
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>, <Thread(th1, started 6676)>, <Thread(th2, started 5500)>, <Thread(th3, started 9596)>]
Thread name:th3 = 1000
Thread name:th1 = 20
Thread name:th2 = 200
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>, <Thread(th1, started 6676)>, <Thread(th2, started 5500)>, <Thread(th3, started 9596)>]
Thread name:th3 = 2000
Thread name:th1 = 30
Thread name:th2 = 300
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>, <Thread(th1, started 6676)>, <Thread(th2, started 5500)>, <Thread(th3, started 9596)>]
Thread name:th3 = 3000
Thread name:th1 = 40
Thread name:th2 = 400
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>, <Thread(th1, started 6676)>, <Thread(th2, started 5500)>, <Thread(th3, started 9596)>]
Thread name:th3 = 4000
Thread name:th1 = 50
Thread name:th2 = 500
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>, <Thread(th3, started 9596)>]
Thread name:th3 = 5000
Threads Info:
[<_MainThread(MainThread, started 12140)>, <Thread(SockThread, started daemon 6052)>]
'''
