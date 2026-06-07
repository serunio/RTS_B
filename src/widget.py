from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QPen, QBrush
from graph import Graph
from agent import Agent
import time 
import math

class GraphWidget(QWidget):
    def __init__(self, graph: Graph, agent: Agent):
        super().__init__()
        self.graph = graph
        self.agent = agent

        self.timer = QTimer()
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)

        self.weight_timer = QTimer()
        self.weight_timer.timeout.connect(self.graph.randomize_edge_weights)
        self.weight_timer.start(5000)  # co 2 sekundy

        self.last_time = time.time()

        self.scale = 40
        self.offset_x = 200
        self.offset_y = 200

        self.node_radius = 6

    def paintEvent(self, event):
        painter = QPainter(self)

        # edges
        for u, v in self.graph.G.edges():
            w = self.graph.G[u][v]["weight"]
            if (u, v) in self.graph.path_edges:
                painter.setPen(QPen(Qt.blue, w))
            else:   
                painter.setPen(QPen(Qt.gray, w))
            x1, y1 = self._to_screen(self.graph.pos[u])
            x2, y2 = self._to_screen(self.graph.pos[v])
            painter.drawLine(x1, y1, x2, y2)

        # nodes
        for n, (x, y) in self.graph.pos.items():
            if n in self.graph.goals:
                painter.setBrush(QBrush(Qt.yellow))
            else:
                painter.setBrush(QBrush(Qt.white))
            painter.setPen(QPen(Qt.black, 0.5))
            sx, sy = self._to_screen((x, y))
            painter.drawEllipse(sx - self.node_radius,
                                sy - self.node_radius,
                                self.node_radius * 2,
                                self.node_radius * 2)

        # agent
        ax, ay = self._to_screen(self.agent.position)
        painter.setBrush(QBrush(Qt.red))
        painter.drawEllipse(ax - 7, ay - 7, 14, 14)


    def _to_screen(self, pos):
        x, y = pos
        return int(x * self.scale + self.offset_x), int(y * self.scale + self.offset_y)

    def tick(self):
        now = time.time()
        dt = now - self.last_time
        self.last_time = now

        self.agent.update(dt)
        self.update()