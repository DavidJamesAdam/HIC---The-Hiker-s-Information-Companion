import board
import busio
from adafruit_bme280 import basic as adafruit_bme280
from adafruit_lc709203f import LC709203F

def initialize_sensors():
    i2c = busio.I2C(board.GP1, board.GP0)  # SCL, SDA
    
    while not i2c.try_lock():
        pass

    # Scan for devices
    devices = i2c.scan()
    print("I2C devices found:", [hex(d) for d in devices])

    i2c.unlock()
    bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c)
    print(bme280)
    sensor = LC709203F(i2c)
    print(sensor)
    return bme280, sensor

def configure_sensor(bme280, sensor):
    # print("IC version:", hex(sensor.ic_version))
    # change this to match the location's pressure (hPa) at sea level
    bme280.sea_level_pressure = 996.21