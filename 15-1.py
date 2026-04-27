#15.1
import multiprocessing
import time
import os
from random import choice

def whoami(name):
    print("I'm %s, in process %s" % (name, os.getpid()))

def randtime():
    result = choice([0,1])
    return result

def time1(name):
    whoami(name)
    print(time.ctime(time.time()))

def time2(name):
    whoami(name)
    print(time.ctime(time.time()))

def time3(name):
    whoami(name)
    print(time.ctime(time.time()))

if __name__ == "__main__":
    whoami("main")
    p = multiprocessing.Process(target=time1, args=("the first time",))
    time.sleep(randtime())
    p.start()
    p = multiprocessing.Process(target=time2, args=("the second time",))
    time.sleep(randtime())
    p.start()
    p = multiprocessing.Process(target=time3, args=("the third time",))
    time.sleep(randtime())
    p.start()