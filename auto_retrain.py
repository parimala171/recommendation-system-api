import time
import os

while True:
    print("Retraining recommendation model...")
    os.system("python retrain.py")
    time.sleep(3600)