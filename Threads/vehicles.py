


import threading
from abc import ABC, abstractmethod


# "Interfaces"
class Drivable(ABC):
    @abstractmethod
    def drive(self) -> str: ...


class Floatable(ABC):
    @abstractmethod
    def sail(self) -> str: ...


class Flyable(ABC):
    @abstractmethod
    def fly(self) -> str: ...


class Vehicle(ABC):
    _count = 0                      # class-level (static) state, shared by all threads
    _count_lock = threading.Lock()  # NEW: guards _count

    def __init__(self, name: str, passengers: int, **kwargs):
        super().__init__(**kwargs)
        with Vehicle._count_lock:   # NEW: only one thread updates the count at a time
            Vehicle._count += 1
        self._name = name
        self._passengers = passengers

    @property
    def name(self) -> str:
        return self._name

    @property
    def passengers(self) -> int:
        return self._passengers

    @abstractmethod
    def move(self) -> str:
        """Every concrete vehicle must say how it moves."""

    def describe(self) -> str:
        return f"{type(self).__name__} '{self._name}' (seats {self._passengers})"

    @staticmethod
    def total_built() -> int:
        with Vehicle._count_lock:
            return Vehicle._count


class Car(Vehicle, Drivable):
    def __init__(self, name: str, passengers: int, wheels: int = 4, **kwargs):
        super().__init__(name=name, passengers=passengers, **kwargs)
        self._wheels = wheels

    def drive(self) -> str:
        return f"{self.name} drives on {self._wheels} wheels"

    def move(self) -> str:
        return self.drive()


class Boat(Vehicle, Floatable):
    def __init__(self, name: str, passengers: int, hull: str = "fiberglass", **kwargs):
        super().__init__(name=name, passengers=passengers, **kwargs)
        self._hull = hull

    def sail(self) -> str:
        return f"{self.name} sails with a {self._hull} hull"

    def move(self) -> str:
        return self.sail()


class Plane(Vehicle, Flyable):
    def __init__(self, name: str, passengers: int, wingspan_m: float = 10.0, **kwargs):
        super().__init__(name=name, passengers=passengers, **kwargs)
        self._wingspan = wingspan_m

    def fly(self) -> str:
        return f"{self.name} flies with a {self._wingspan} m wingspan"

    def move(self) -> str:
        return self.fly()


class AmphibiousCar(Car, Boat):
    """Diamond: inherits two concrete classes that share Vehicle."""

    def __init__(self, name: str, passengers: int):
        super().__init__(name=name, passengers=passengers, wheels=4, hull="steel")

    def move(self) -> str:
        return f"{self.drive()}, then {self.sail()}"


class Seaplane(Plane, Floatable):
    """One concrete parent + an extra interface."""

    def sail(self) -> str:
        return f"{self.name} taxis across the water on pontoons"

    def move(self) -> str:
        return f"{self.sail()}, then {self.fly()}"
