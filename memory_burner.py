import time

data = []

for i in range(200):
    data.append([0] * 1_250_000)
    time.sleep(0.1)

time.sleep(20)
