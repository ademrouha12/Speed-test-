import time

def speedtest (func):

    def wrapper ():
        start = time.time()
        func ()
        end = time.time()
        print (f"Execution time: {end - start:.4f} seconds")
    return wrapper

@speedtest

def bigLoop():
    for number in range(1, 20000):
        pass # فقط عدّ بدون طباعة

bigLoop()
