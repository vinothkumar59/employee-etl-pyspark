from time import perf_counter


def start_timer():
    return perf_counter()


def stop_timer(start_time):
    return round(perf_counter() - start_time, 2)