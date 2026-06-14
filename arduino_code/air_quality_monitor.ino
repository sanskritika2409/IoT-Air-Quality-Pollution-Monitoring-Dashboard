#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11

#define MQ135_PIN 34
#define BUZZER 26
#define LED 27

DHT dht(DHTPIN, DHTTYPE);

void setup()
{
  Serial.begin(115200);

  pinMode(MQ135_PIN, INPUT);
  pinMode(BUZZER, OUTPUT);
  pinMode(LED, OUTPUT);

  dht.begin();
}

void loop()
{
  int airQuality = analogRead(MQ135_PIN);

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  String status;

  if(airQuality < 1000)
  {
    status = "GOOD";
    digitalWrite(LED, LOW);
    digitalWrite(BUZZER, LOW);
  }
  else if(airQuality < 2500)
  {
    status = "MODERATE";
    digitalWrite(LED, HIGH);
    digitalWrite(BUZZER, LOW);
  }
  else
  {
    status = "HAZARDOUS";
    digitalWrite(LED, HIGH);
    digitalWrite(BUZZER, HIGH);
  }

  Serial.println("---------------");
  Serial.print("Air Quality: ");
  Serial.println(airQuality);

  Serial.print("Temperature: ");
  Serial.println(temperature);

  Serial.print("Humidity: ");
  Serial.println(humidity);

  Serial.print("Status: ");
  Serial.println(status);

  delay(3000);
}