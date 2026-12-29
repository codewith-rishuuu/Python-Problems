"""Daily temperatures: days until a warmer temperature."""
def daily_temperatures(temperatures):
    answer = [0] * len(temperatures)
    stack = []
    for day, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            answer[previous] = day - previous
        stack.append(day)
    return answer
