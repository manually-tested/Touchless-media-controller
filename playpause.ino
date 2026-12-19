// ==========================================
// ARDUINO GESTURE SENDER CODE
// ==========================================

// Define pins (Assuming an Ultrasonic sensor like HC-SR04 is used, or adjust for your setup)
const int trigPin = 7;
const int echoPin = 6;

void setup() {
  // Start serial communication at 9600 baud (must match Python BAUD_RATE)
  Serial.begin(9600);
  
  // Set sensor pins
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

void loop() {
  // 1. Get distance or sensor reading
  long duration, distance;
  
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  
  duration = pulseIn(echoPin, HIGH);
  distance = duration * 0.034 / 2; // Convert to cm

  // 2. Evaluate gesture conditions and send commands to Python
  if (distance > 0 && distance < 10) {
    // Hand close -> Volume Up command
    Serial.println("up");
    delay(500); // Debounce delay so it doesn't spam commands too fast
  } 
  else if (distance >= 10 && distance < 20) {
    // Hand medium distance -> Volume Down command
    Serial.println("down");
    delay(500);
  } 
  else if (distance >= 20 && distance < 30) {
    // Hand far -> Play/Pause command
    Serial.println("pp");
    delay(500);
  }

  delay(100); // Chhota sa break loop ke beech me
}