import random
import threading
import time

from vehicles import AmphibiousCar, Boat, Car, Plane, Seaplane, Vehicle

# Shared data that every thread updates
passengers_moved = 0
lock = threading.Lock()


def take_trip(vehicle: Vehicle) -> None:
    """Runs on a separate thread for each vehicle."""
    global passengers_moved


    time.sleep(random.uniform(0.1, 0.5))
    print(f"[{threading.current_thread().name}] {vehicle.move()}")

    # Only one thread may change the shared total at a time
    with lock:
        passengers_moved += vehicle.passengers


def main() -> None:
    fleet = [
        Car("Civic", 5),
        Boat("Minnow", 6),
        Plane("Cessna", 4, wingspan_m=11.0),
        AmphibiousCar("Duck", 4),
        Seaplane("Otter", 10, wingspan_m=17.7),
    ]

    threads = [threading.Thread(target=take_trip, args=(v,), name=v.name) for v in fleet]

    for t in threads:
        t.start()


    for t in threads:
        t.join()

    print(f"\nAll trips done. Passengers moved: {passengers_moved}, "
          f"vehicles built: {Vehicle.total_built()}")


if __name__ == "__main__":
    main()
