from abc import ABC, abstractmethod

class Agent(ABC):
    def __init__(self, id:str, attributes:dict):
        self.aid = id
        self.attributes = dict(attributes)
        self.alive = True

    @abstractmethod
    def _agent_tick(self, model) -> bool:
        """Subclasses specify logic for marginal action set, and return a bool on completion"""
        pass

    # Stock abstract methods
    

    # Edge abstract methods
    def in_edges():
        pass

    def out_edges():
        pass

    def edge_query():
        pass

    # Flow abstract methods
