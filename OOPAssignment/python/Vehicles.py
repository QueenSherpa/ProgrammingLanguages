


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
    _count = 0  # class-level (static) state

    def __init__(self, name: str, passengers: int, **kwargs):
        super().__init__(**kwargs)          # cooperative
        Vehicle._count += 1
        self._name = name                   # "protected" by convention only
        self._passengers = passengers

    @property
    def name(self) -> str:                  # read-only property
        return self._name

    @abstractmethod
    def move(self) -> str:
        """Every concrete vehicle must say how it moves."""

    def describe(self) -> str:
        return f"{type(self).__name__} '{self._name}' (seats {self._passengers})"

    @staticmethod
    def total_built() -> int:
        return Vehicle._count


# Single-inheritance subclasses that also implement an interface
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


# Multiple inheritance
class AmphibiousCar(Car, Boat):
    """Diamond: inherits two concrete classes that share Vehicle."""

    def __init__(self, name: str, passengers: int):
        super().__init__(name=name, passengers=passengers, wheels=4, hull="steel")

    def move(self) -> str:
        # Explicitly use behaviour from both parents
        return f"{self.drive()}, then {self.sail()}"


class Seaplane(Plane, Floatable):
    """One concrete parent + an extra interface."""

    def sail(self) -> str:
        return f"{self.name} taxis across the water on pontoons"

    def move(self) -> str:
        return f"{self.sail()}, then {self.fly()}"


# Demo
def main() -> None:
    fleet: list[Vehicle] = [
        Car("Civic", 5),
        Boat("Minnow", 6),
        Plane("Cessna", 4, wingspan_m=11.0),
        AmphibiousCar("Duck", 4),
        Seaplane("Otter", 10, wingspan_m=17.7),
    ]

    print("== Polymorphism: every Vehicle can move() ==")
    for v in fleet:
        print(f"  {v.describe():40} -> {v.move()}")

    print("\n== Interface checks (isinstance) ==")
    for v in fleet:
        caps = [i.__name__ for i in (Drivable, Floatable, Flyable) if isinstance(v, i)]
        print(f"  {v.name:8} implements {', '.join(caps)}")

    print("\n== Diamond resolution (C3 MRO) for AmphibiousCar ==")
    print("  " + " -> ".join(c.__name__ for c in AmphibiousCar.__mro__))

    print(f"\nVehicles built: {Vehicle.total_built()} "
          "(Vehicle.__init__ ran once per object despite the diamond)")

    print("\n== Abstract classes can't be instantiated ==")
    try:
        Vehicle("Generic", 1)  # type: ignore[abstract]
    except TypeError as e:
        print(f"  TypeError: {e}")


if __name__ == "__main__":
    main()
