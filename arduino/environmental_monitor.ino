#include <DHT.h>
#include <LiquidCrystal.h>
#define DHTPIN 7
#define DHTTYPE DHT11
const int LED_PIN = 8;
const float ALERT_C = 30.0;
DHT dht(DHTPIN, DHTTYPE);
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);
void setup() {
  Serial.begin(9600);
  dht.begin();
  lcd.begin(16, 2);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
}
void loop() {
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (isnan(t) || isnan(h)) {
    digitalWrite(LED_PIN, LOW);
    lcd.setCursor(0, 0); lcd.print("Sensor error    ");
    lcd.setCursor(0, 1); lcd.print("Check DHT11     ");
    delay(2000);
    return;
  }
  bool alert = t > ALERT_C;
  digitalWrite(LED_PIN, alert ? HIGH : LOW);
  lcd.setCursor(0, 0);
  lcd.print("Temp: "); lcd.print(t, 1); lcd.print(" C    ");
  lcd.setCursor(0, 1);
  lcd.print("RH: "); lcd.print(h, 1); lcd.print("%       ");
  Serial.print(t, 1); Serial.print(','); Serial.println(h, 1);
  delay(2000);
}
