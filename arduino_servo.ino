/*
  Arduino Servo Control for Automated Defect Sorting
  
  Hardware Setup:
  - Servo connected to Pin 9
  - Defect position: 0 degrees
  - Normal position: 180 degrees
  - Neutral position: 90 degrees
*/

#include <Servo.h>

Servo sortingServo;

// Servo positions
const int DEFECT_POSITION = 0;      // Rotate left for defect
const int NORMAL_POSITION = 180;    // Rotate right for normal
const int NEUTRAL_POSITION = 90;    // Center/neutral position
const int SERVO_PIN = 9;

void setup() {
  Serial.begin(9600);
  sortingServo.attach(SERVO_PIN);
  
  // Start at neutral position
  sortingServo.write(NEUTRAL_POSITION);
  delay(500);
  
  Serial.println("Arduino Defect Sorting System Ready");
  Serial.println("Commands: DEFECT, NORMAL, RESET");
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    
    if (command == "DEFECT") {
      sortToDefect();
    }
    else if (command == "NORMAL") {
      sortToNormal();
    }
    else if (command == "RESET") {
      resetPosition();
    }
    else {
      Serial.println("ERROR: Unknown command");
    }
  }
}

void sortToDefect() {
  Serial.println("Sorting to DEFECT bin");
  sortingServo.write(DEFECT_POSITION);
  delay(1000);  // Wait for sorting
  resetPosition();  // Auto-reset
}

void sortToNormal() {
  Serial.println("Sorting to NORMAL path");
  sortingServo.write(NORMAL_POSITION);
  delay(1000);  // Wait for sorting
  resetPosition();  // Auto-reset
}

void resetPosition() {
  Serial.println("Resetting to neutral");
  sortingServo.write(NEUTRAL_POSITION);
  delay(500);
  Serial.println("READY");
}
