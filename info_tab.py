import displayio
from adafruit_display_text import label
from adafruit_display_shapes.line import Line
import terminalio

def create_infoTab(splash, bme280, sensor): 
    infoTab = displayio.Group()
    splash.append(infoTab)

    infoTab.append(Line(0, 64, 128, 64, 0xffffff))
    infoTab.append(Line(64, 0, 64, 128, 0xffffff))
    # Temperature
    temperature = label.Label(terminalio.FONT,
                              text = str("%.2f"%(bme280.temperature)) + " C",
                              color = 0xffffff,
                              anchor_point = (0.5, 0.5),
                              anchored_position = (128/4,128/4),
                              )
    tempTitleInfo = label.Label(terminalio.FONT,
                              text = str("Temp."),
                              color = 0xffffff,
                              anchor_point = (0, 0),
                              anchored_position = (0, 0),
                              )
    # Humidity
    humidity = label.Label(terminalio.FONT,
                              text = str("%.2f"%(bme280.relative_humidity)) + "%",
                              color = 0xffffff,
                              anchor_point = (0.5, 0.5),
                              anchored_position = (64+32,32),
                              )
    humTitleInfo = label.Label(terminalio.FONT,
                              text = str("Humid."),
                              color = 0xffffff,
                              anchor_point = (0, 0),
                              anchored_position = (68, 0),
                              )
    # Pressure
    pressure = label.Label(terminalio.FONT,
                              text = str("%.2f"%(bme280.pressure)) + "hPa",
                              color = 0xffffff,
                              anchor_point = (0.5, 0.5),
                              anchored_position = (30,64+32),
                              )
    presTitleInfo = label.Label(terminalio.FONT,
                              text = str("Press."),
                              color = 0xffffff,
                              anchor_point = (0, 0),
                              anchored_position = (0, 68),
                              )
    # Altitude
    altitude = label.Label(terminalio.FONT,
                              text = str("%.2f"%(bme280.altitude)) + "m",
                              color = 0xffffff,
                              anchor_point = (0.5, 0.5),
                              anchored_position = (64+32,64+32),
                              )
    altTitleInfo = label.Label(terminalio.FONT,
                              text = str("Alt."),
                              color = 0xffffff,
                              anchor_point = (0, 0),
                              anchored_position = (68, 68),
                              )

    # Battery
    battery = label.Label(terminalio.FONT,
                              text = str("%.2f"%(sensor.cell_percent)) + "%",
                              color = 0xffffff,
                              anchor_point = (1, 1),
                              anchored_position = (128,128),
                              )

    infoTab.append(temperature)
    infoTab.append(tempTitleInfo)
    infoTab.append(humidity)
    infoTab.append(humTitleInfo)
    infoTab.append(pressure)
    infoTab.append(presTitleInfo)
    infoTab.append(altitude)
    infoTab.append(altTitleInfo)
    infoTab.append(battery)

    return infoTab, temperature, pressure, altitude, humidity, battery