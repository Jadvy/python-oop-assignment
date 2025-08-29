"""
Activity 2: Polymorphism Challenge
- Base class: Vehicle with move()
- Subclasses override move() differently
"""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List

class Vehicle(ABC):
    @abstractmethod
    def move(self) -> str:
        """Return a description of movement."""

class Car(Vehicle):
    def move(self) -> str:
        return "Driving"

class Plane(Vehicle):
    def move(self) -> str:
        return "Flying"

class Bicycle(Vehicle):
    def move(self) -> str:
        return "Pedaling"

class Boat(Vehicle):
    def move(self) -> str:
        return "Sailing"

def demo():
    fleet: List[Vehicle] = [Car(), Plane(), Bicycle(), Boat()]
    for v in fleet:
        # Same call, different behavior (polymorphism)
        print(f"{v.__class__.__name__}: {v.move()}")

if __name__ == "__main__":
    demo()