from ti_system import *
import ti_plotlib as plt

x = recall_list("1")
e = recall_list("3")
plt.cls()
plt.auto_window(x, e)
plt.axes("on")
plt.title("Residuals")
plt.color(255, 0, 0)
plt.scatter(x, e, "x")
plt.show_plot()
