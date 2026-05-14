import time
def current_time():
    local_struct = time.localtime()
    hour = local_struct.tm_hour
    minute = local_struct.tm_min
    c_time = f"{hour}:{minute}"
    return c_time #returns current time as a string