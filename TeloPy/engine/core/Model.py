from abc import ABC, abstractmethod

from .model_utilities import Graph, Edge

class Model(ABC):
    def __init__(self, agents:list, duration:int):
        self.agents = list(agents)
        self.graph = Graph()
        self.duration = duration
        self.t = 0

    def _model_tick(self):
        """
        Tick the system forward one step and require each agent
        to complete its tick successfully.
        """
        if self.t >= self.duration:
            raise StopIteration("Model has completed all ticks.")

        for agent in self.agents:
            completed = agent._agent_tick()
            if not completed:
                raise RuntimeError(f"Agent {agent} did not complete its tick actions.")

        self.t += 1