import time

def measure_time(function):
    start = time.time()
    result = function()
    end = time.time()
    
    return result, end - start