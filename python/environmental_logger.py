import argparse
import csv
import time
import serial

parser = argparse.ArgumentParser(description="Log DHT11 measurements over Arduino USB serial")
parser.add_argument("--port", required=True, help="Arduino COM port, e.g. COM3")
parser.add_argument("--output", default="environmental_data.csv")
args = parser.parse_args()

with serial.Serial(args.port, 9600, timeout=3) as arduino, open(args.output, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Time_s", "Temperature_C", "Humidity_percent"])
    start = time.monotonic()
    time.sleep(2)
    try:
        while True:
            line = arduino.readline().decode(errors="replace").strip()
            parts = line.split(",")
            if len(parts) != 2:
                continue
            try:
                temperature, humidity = map(float, parts)
            except ValueError:
                continue
            elapsed = time.monotonic() - start
            writer.writerow([round(elapsed, 3), temperature, humidity])
            file.flush()
            print(f"{elapsed:.1f}s  {temperature:.1f} C  {humidity:.1f}%")
    except KeyboardInterrupt:
        print("Logging stopped; data saved to", args.output)
