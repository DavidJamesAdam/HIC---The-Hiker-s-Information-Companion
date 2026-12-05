import displayio
from adafruit_display_text import label
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.sparkline import Sparkline
import terminalio

def create_altGraph(splash, bme280, chart_width, chart_height, xStart, yStart):
    altGraph = displayio.Group()
    splash.append(altGraph)

    # Minimum altitude
    alt = bme280.altitude

    # Title
    altTitle = label.Label(terminalio.FONT,
                              text = "Altitude (mtr x100)",
                              color = 0xffffff,
                              anchor_point = (1, 0.5),
                              anchored_position = (128, 5)
                              )
    altGraph.append(altTitle)

    # Horizontal lines and y axis labels
    for x in range(123, 8, -int(150/10)):
        maxAlt_area = label.Label(terminalio.FONT,
                              text = str(alt),
                              color = 0xffffff,
                              anchor_point = (0, 0.5),
                              anchored_position = (0, x)
                              )
        altGraph.append(maxAlt_area)
        altGraph.append(Line(18, x, 126, x, 0x006622))
        alt += 1

    # Vertical lines to complete the graph
    for x in range(18, 128, int(120/10)):
        altGraph.append(Line(x, 18, x, 123, 0x006622))

    # Dynamic graph line that displays data
    # altSparkline = Sparkline(width = chart_width,
    #                        height = chart_height,
    #                        max_items = 120,
    #                        y_min = 500,
    #                        y_max = 1200,
    #                        x = 19,
    #                        y = 14,
    #                        color = 0xff0000)
    # altGraph.append(altSparkline)

    return altGraph