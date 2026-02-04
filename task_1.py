string = '1h 45m,360s,25m,30m 120s,2h 60s'
sum_minutes = 0
for time in string.split(','):
    minutes = time.split()
    for minute in minutes:
        if 'h' in minute:
            sum_minutes += int(minute.replace('h', '')) * 60
        elif 'm' in minute:
            sum_minutes += int(minute.replace('m', ''))
        elif 's' in minute:
            sum_minutes += int(minute.replace('s', '')) // 60
print(sum_minutes)
