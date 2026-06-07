from PyQt5.QtWidgets import QApplication
from widget import GraphWidget
from graph import Graph
from agent import Agent
import sys
import networkx as nx
from solver import Solver

app = QApplication(sys.argv)
g = Graph()
g.generate_grid()
g.random_goals()

a = Agent(g)

w = GraphWidget(g, a)
w.resize(800, 600)
w.show()

sys.exit(app.exec_())


