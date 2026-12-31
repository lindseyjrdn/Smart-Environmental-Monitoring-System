# Smart Environmental Monitoring System

**Arduino UNO R3 · DHT11 · LCD1602 · Python · Data acquisition**

A low-voltage environmental monitor that reads temperature and relative humidity, displays measurements on a 16×2 LCD, controls a temperature-threshold LED indicator, and records serial measurements for analysis in Python.

## Project highlights

- Acquired temperature (°C) and relative humidity (%) from a DHT11 sensor.
- Displayed live values on a 16-pin LCD1602 using the Arduino `LiquidCrystal` library.
- Designed a red LED alert for temperatures above **30 °C**. The LED initially failed a blink test and was later reported fixed; the exact repair has not been documented.
- Logged measurements through USB serial to CSV using Python and generated time-series visualizations.
- Troubleshot sensor readings, COM-port access, and a blocking Matplotlib display call.

## Results

The supplied summary-statistics file reports the following for the **plotted dataset** (not the separate trials):

| Metric | Temperature | Relative humidity |
|---|---:|---:|
| Mean | 21.59 °C | 50.43% |
| Minimum | 21.4 °C | 46% |
| Maximum | 22.8 °C | 70% |

Three additional CSV trials are included:

| Trial | Observation |
|---|---|
| Ambient (`ambient_data.csv`) | Gradual cooling, modest humidity variation over approximately 7 minutes. |
| Humidity response (`humidity_test.csv`) | Humidity increased from 43% to 97%, while temperature increased from 22.9 °C to 30.0 °C. |
| Temperature-hand response (`temperaturehand_test.csv`) | Temperature increased from 21.3 °C to 22.7 °C over approximately 136 seconds; humidity ranged from 44% to 47%. |

### Plots

![Combined temperature and humidity plot](figures/environmental_graph.png)

![Humidity versus time](figures/humidity_graph.png)

Additional submitted plots: [temperature](figures/temperature_vs_time_additional.png) · [humidity](figures/humidity_additional.png). These ~70-second plots do **not** match the duration/endpoints of `temperaturehand_test.csv` and should not be represented as graphs of that CSV.

## Hardware

- ELEGOO UNO R3 and USB cable
- DHT11 sensor module
- LCD1602 16-pin display and 10 kΩ contrast potentiometer
- Red LED, 220 Ω current-limiting resistor
- Breadboard and jumper wires

### Wiring used in the project

| Device connection | UNO connection |
|---|---|
| DHT11 signal | D7 |
| DHT11 VCC / GND | 5V / GND |
| LCD RS / E | D12 / D11 |
| LCD D4 / D5 / D6 / D7 | D5 / D4 / D3 / D2 |
| LCD VSS / VDD / RW | GND / 5V / GND |
| LCD VO | 10 kΩ potentiometer wiper (outer terminals to 5V and GND) |
| LCD backlight A / K | 5V through appropriate resistor / GND |
| LED anode | D8 through 220 Ω resistor |
| LED cathode | GND |

**Safety:** Disconnect USB power before rewiring. The LCD's D7 label is not Arduino pin D7. Check your DHT11 module's actual printed pin labels; bare four-pin sensors require different wiring.

## Repository layout

```text
smart-environmental-monitor/
├── README.md
├── requirements.txt
├── arduino/
│   └── environmental_monitor.ino
├── python/
│   ├── environmental_logger.py
│   └── environmental_analysis.py
├── data/
│   ├── ambient_data.csv
│   ├── humidity_test.csv
│   ├── temperaturehand_test.csv
│   └── environmental_statistics.csv
├── figures/
│   ├── environmental_graph.png
│   ├── humidity_graph.png
│   ├── temperature_vs_time_additional.png
│   └── humidity_additional.png
└── docs/
    └── technical_report.docx
```

## Reproduce the project

1. Assemble the low-voltage circuit according to the wiring table. Confirm that any required headers are soldered.
2. In Arduino IDE, install **DHT sensor library by Adafruit** and **Adafruit Unified Sensor**. The standard `LiquidCrystal` library is used for the display.
3. Open `arduino/environmental_monitor.ino`, select **Arduino Uno** and the correct port, and upload.
4. Install Python dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Close Arduino Serial Monitor and Serial Plotter. List COM ports:

   ```powershell
   python -m serial.tools.list_ports
   ```
6. Run the logger using your actual port (example only):

   ```powershell
   python python/environmental_logger.py --port COM3 --output data/new_run.csv
   ```

   Press **Ctrl+C** to stop. This avoids overwriting existing experimental files.
7. Generate plots and summary statistics for a chosen dataset:

   ```powershell
   python python/environmental_analysis.py --input data/new_run.csv --output figures/new_run
   ```

   The analysis creates PNG plots and a summary CSV. Run it separately for each experimental trial.

## Engineering lessons

The build was validated in stages: sensor, LCD, LED, serial logging, and analysis. A standalone blink test helped isolate the initial LED failure from the temperature-control logic. A serial-port permission error occurred when COM access was unavailable; closing other serial applications resolved the workflow. Plot generation was updated to save figures before calling `plt.show()`.

## Limitations and next steps

- No calibrated reference was used, so **measurement accuracy was not established**.
- Record the exact LED repair and confirm the threshold alert in a controlled test.
- Standardize environmental stimuli and trial duration to compare responses.
- Add a timestamped logging protocol and investigate closely spaced ambient timestamps near 431.5 s.

## Report

Technical report: [Smart_Environmental_Monitoring_System_Report.pdf](https://github.com/user-attachments/files/37039278/Smart_Environmental_Monitoring_System_Report.pdf)


## Author

Lindsey G. Jordan · Electrical engineering project portfolio

*The Arduino and Python scripts in this repository are clean, reconstructed implementations based on the documented wiring and workflow, not copies of the original local source files.*
