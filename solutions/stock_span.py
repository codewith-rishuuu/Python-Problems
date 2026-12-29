"""Stock span using a monotonic decreasing stack."""
def stock_span(prices):
    spans = []
    stack = []
    for index, price in enumerate(prices):
        while stack and prices[stack[-1]] <= price:
            stack.pop()
        spans.append(index + 1 if not stack else index - stack[-1])
        stack.append(index)
    return spans
