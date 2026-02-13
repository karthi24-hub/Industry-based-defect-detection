"""
Arduino Communication Module
Python → Arduino serial communication for automated sorting
"""

import serial
import serial.tools.list_ports
import time

class ArduinoController:
    """Controls Arduino servo motor for defect sorting"""
    
    def __init__(self, port=None, baudrate=9600, timeout=1):
        """
        Args:
            port: COM port (e.g., 'COM3' on Windows, '/dev/ttyUSB0' on Linux)
            baudrate: Communication speed
            timeout: Serial timeout in seconds
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.serial_conn = None
        
        if port is None:
            port = self.auto_detect_port()
        
        if port:
            try:
                self.serial_conn = serial.Serial(port, baudrate, timeout=timeout)
                time.sleep(2)  # Wait for Arduino to reset
                print(f"✓ Connected to Arduino on {port}")
            except Exception as e:
                print(f"⚠️  Failed to connect to Arduino: {e}")
        else:
            print("⚠️  No Arduino detected. Running in simulation mode.")
    
    def auto_detect_port(self):
        """Auto-detect Arduino port"""
        ports = serial.tools.list_ports.comports()
        for port in ports:
            if 'Arduino' in port.description or 'CH340' in port.description or 'USB' in port.description:
                return port.device
        return None
    
    def send_command(self, command):
        """Send command to Arduino"""
        if self.serial_conn and self.serial_conn.is_open:
            try:
                self.serial_conn.write(f"{command}\n".encode())
                time.sleep(0.1)
                
                # Read response
                if self.serial_conn.in_waiting:
                    response = self.serial_conn.readline().decode().strip()
                    return response
                return "OK"
            except Exception as e:
                print(f"Error sending command: {e}")
                return None
        else:
            print(f"[SIMULATION] Command: {command}")
            return "SIMULATED"
    
    def sort_defect(self):
        """Rotate servo to defect bin"""
        print("→ Sorting to DEFECT BIN")
        return self.send_command("DEFECT")
    
    def sort_normal(self):
        """Rotate servo to normal path"""
        print("→ Sorting to NORMAL PATH")
        return self.send_command("NORMAL")
    
    def reset_position(self):
        """Reset servo to neutral position"""
        print("→ Resetting servo position")
        return self.send_command("RESET")
    
    def close(self):
        """Close serial connection"""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
            print("✓ Arduino connection closed")


if __name__ == '__main__':
    print("\n" + "="*60 + "\nARDUINO CONTROLLER TEST\n" + "="*60)
    
    controller = ArduinoController()
    
    print("\nTesting servo commands...")
    controller.sort_defect()
    time.sleep(1)
    controller.reset_position()
    time.sleep(1)
    controller.sort_normal()
    time.sleep(1)
    controller.reset_position()
    
    controller.close()
    print("\n" + "="*60 + "\nTEST COMPLETE\n" + "="*60)
