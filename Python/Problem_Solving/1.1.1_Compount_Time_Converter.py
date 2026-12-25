# Method 1
# seconds = int(input('Number of Seconds: '))
# lst = []

# for i in range(3):
#     lst.append(seconds % 60)
#     seconds = seconds // 60

# if lst[2] > 23:
#     lst.append(lst[2]//24)
#     lst[2] = lst[2]%24
# else:
#     lst.append(0) 

# print(f"{lst[3]}:{lst[2]:02d}:{lst[1]:02d}:{lst[0]:02d}")

# Method 2

# seconds = int(input('Number of Seconds: '))
# if seconds < 0:
#     raise ValueError("Seconds must be non negative")

# minutes, sec = divmod(seconds,60)
# hours, mins = divmod(minutes,60)
# days, hrs = divmod(hours,24) # divmod takes first as dividend and second as divisor and provides quotient and remainder respectively

# print(f"{days}:{hrs:02d}:{mins:02d}:{sec:02d}")

# Best Method

def format_seconds(total_seconds: int) -> tuple[int, int, int, int]:
    if total_seconds < 0:
        raise ValueError("Seconds must be non-negative.")

    minutes, seconds = divmod(total_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    return days, hours, minutes, seconds


days, hours, minutes, seconds = format_seconds(90861)
print(f"{days}:{hours:02d}:{minutes:02d}:{seconds:02d}")  # 1:01:01:01