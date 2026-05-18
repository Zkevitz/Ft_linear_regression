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
def plot(x : list, y : list,
         theta0 : float = 0.0,
         theta1 : float = 0.0,
         graph_type = GraphType.LINE,
         title = "No title",
         x_label = "X",
         y_label = "Y"):

    plot_func = PLOT_FUNCTIONS.get(graph_type)

    if not plot_func:
        raise ValueError("Graph type non supporté")

    x_theta_points, y_theta_points = calculateThetaLine(
        x, y, theta0, theta1
    )

    plt.figure(figsize=(10, 6))

    plot_func(x, y)
    plt.plot(x_theta_points, y_theta_points)

    plt.figtext(
        0.8,
        0.65,
        f"Theta0 : {theta0:.2f}\nTheta1 : {theta1:.6f}",
        fontsize=10,
        bbox=dict(
            boxstyle="round",
            facecolor="white",
            edgecolor="black"
        )
    )

    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)

    plt.tight_layout(rect=[0, 0, 0.88, 1])

    plt.show()

def dataBox():
    pass
def calculateThetaLine(x, y, theta0, theta1) :
    x_line = [min(x), max(x)]
    y_line = [theta0 + theta1 * min(x), theta0 + theta1 * max(x)]

    print(x_line, y_line)
    return x_line, y_line