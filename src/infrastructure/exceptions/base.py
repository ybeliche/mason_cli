from dataclasses import dataclass


@dataclass(eq=False)
class InfrastructureError(Exception):
    message: str = 'Infrastructure error'
