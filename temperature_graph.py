import displayio
from adafruit_display_text import label
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.sparkline import Sparkline
import terminalio

def create_tempGraph(splash, bme280, chart_width, chart_height, xStart, yStart): 
    tempGraph = displayio.Group()
    splash.append(tempGraph)

    temp = bme280.temperature

    # Title
    tempTitle = label.Label(terminalio.FONT,
                              text = "Temperature °C",
                              color = 0xffffff,
                              anchor_point = (1, 0.5),
                              anchored_position = (128, 5)
                              )
    tempGraph.append(tempTitle)

    # Horizontal lines and y axis labels
    for x in range(123, yStart, -int(12)):
        maxTemp_area = label.Label(terminalio.FONT,
                              text = str("%.1f"%(temp-2)),
                              color = 0xffffff,
                              anchor_point = (0, 0.5),
                              anchored_position = (0, x)
                              )
        tempGraph.append(maxTemp_area)
        tempHorizontalLine = Line(xStart, x, 123, x, 0x5a5a5a)
        tempGraph.append(tempHorizontalLine)
        temp += .5

    # Vertical lines to complete the graph
    for x in range(xStart, 125, int(120/10)):
        tempGraph.append(Line(x, 15, x, 123, 0x5a5a5a))

    # Dynamic graph line that displays data
    # tempSparkline = Sparkline(width = chart_width,
    #                        height = chart_height,
    #                        max_items = 120,
    #                        y_min = bme280.temperature - 2,
    #                        y_max = bme280.temperature + 3,
    #                        x = xStart + 1,
    #                        y = yStart,
    #                        color = 0x08ff08)
    # tempGraph.append(tempSparkline)

    return tempGraph