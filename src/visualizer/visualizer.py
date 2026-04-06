import matplotlib.pyplot as plt
from enum import Enum
import numpy as np

class GraphType(Enum):
    LINE = 1
    BAR = 2
    POINT = 3

PLOT_FUNCTIONS = {
    GraphType.LINE : plt.plot,
    GraphType.BAR : plt.bar,
    GraphType.POINT : plt.scatter
}
def plot(x : list, y : list, theta0 : float = 0.0, theta1 : float = 0.0,
          graph_type = GraphType.LINE, title = "No title", x_label = "X", y_label = "Y"):
    plot_func = PLOT_FUNCTIONS.get(graph_type)
    if not plot_func:
        raise ValueError("Graph type non supporté")
    
    x_theta_points, y_theta_points = calculateThetaLine(x, y, theta0, theta1)
    #plt.xticks(ticks=np.arange(int(min(x)), int(max(x))+ 1000, 1000))
    plot_func(x, y)
    plt.plot(x_theta_points, y_theta_points)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.show()

def calculateThetaLine(x, y, theta0, theta1) :
    x_line = [min(x), max(x)]
    y_line = [theta0 + theta1 * min(x), theta0 + theta1 * max(x)]

    print(x_line, y_line)
    return x_line, y_line