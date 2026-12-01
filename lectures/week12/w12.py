@dataclass
class Vendor:
"""A vendor that sells groceries or meals."""
name: str
address: str
menu: dict[str, float]
location: tuple[float, float] 

