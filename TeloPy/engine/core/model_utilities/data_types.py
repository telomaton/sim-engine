from dataclasses import dataclass, field

@dataclass
class Edge:
    source: str
    target: str
    edge_type: str
    attributes: dict = field(default_factory=dict)