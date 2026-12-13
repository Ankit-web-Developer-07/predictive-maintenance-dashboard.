import pandas as pd
import random
import time
from datetime import datetime
import os

print("Producer Started")

while True:

    new_data = {
        "time": datetime.now(),
        "temperature": random.randint(60, 100),
        "vibration": round(random.uniform(1, 8), 2),
        "pressure": random.randint(90, 140),
        "rpm": random.randint(1200, 2200),
        "current": random.randint(20, 60)
    }

    df = pd.DataFrame([new_data])

    file_exists = os.path.exists("../sensor_data.csv")

    df.to_csv(
        "../sensor_data.csv",
        mode="a",
        header=not file_exists,
        index=False
    )

    print(new_data)

    time.sleep(5)