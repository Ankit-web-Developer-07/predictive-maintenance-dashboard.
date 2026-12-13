import random
import time

print("Prediction Consumer Started...")

while True:

    probability = round(random.uniform(0, 1), 2)

    print("Failure Probability:", probability)

    if probability > 0.70:
        print("ALERT: High Failure Risk")

    time.sleep(3)