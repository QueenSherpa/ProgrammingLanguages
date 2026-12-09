


import random
import threading
import time

from vehicles import AmphibiousCar, Boat, Car, Plane, Seaplane, Vehicle

LEGS_PER_TRIP = 3  # each trip is split into a few legs

# Shared data that every thread updates
passengers_moved = 0
trips_finished = 0
lock = threading.Lock()


def take_trip(vehicle: Vehicle) -> None:
    """One vehicle's whole trip. Runs on its own thread."""
    global passengers_moved, trips_finished

    print(f"[{vehicle.name}] departs: {vehicle.describe()}")

    for leg in range(1, LEGS_PER_TRIP + 1):
        time.sleep(random.uniform(0.2, 0.6))  # time spent travelling this leg
        print(f"[{vehicle.name}] leg {leg}/{LEGS_PER_TRIP}: {vehicle.move()}")

    # Only one thread may change the shared totals at a time
    with lock:
        passengers_moved += vehicle.passengers
        trips_finished += 1

    print(f"[{vehicle.name}] arrives with {vehicle.passengers} passengers")


def build_fleet() -> list[Vehicle]:
    return [
        Car("Civic", 5),
        Boat("Minnow", 6),
        Plane("Cessna", 4, wingspan_m=11.0),
        AmphibiousCar("Duck", 4),
        Seaplane("Otter", 10, wingspan_m=17.7),
    ]


def run_with_threads(fleet: list[Vehicle]) -> float:
    start = time.perf_counter()

    # 1. Create one thread per vehicle
    threads = [threading.Thread(target=take_trip, args=(v,), name=v.name) for v in fleet]

    # 2. Start them all (they now run at the same time)
    for t in threads:
        t.start()

    # 3. Wait for every thread to finish
    for t in threads:
        t.join()

    return time.perf_counter() - start


def run_one_at_a_time(fleet: list[Vehicle]) -> float:
    start = time.perf_counter()
    for v in fleet:
        take_trip(v)
    return time.perf_counter() - start


def reset_totals() -> None:
    global passengers_moved, trips_finished
    passengers_moved = 0
    trips_finished = 0


def main() -> None:
    fleet = build_fleet()

    print("== Multithreaded: all vehicles travel at once ==")
    threaded_time = run_with_threads(fleet)
    print(f"Trips finished: {trips_finished}, passengers moved: {passengers_moved}")

    reset_totals()
    print("\n== Single thread: vehicles travel one after another ==")
    serial_time = run_one_at_a_time(fleet)
    print(f"Trips finished: {trips_finished}, passengers moved: {passengers_moved}")

    print("\n== Results ==")
    print(f"With threads:   {threaded_time:.2f} s")
    print(f"Without:        {serial_time:.2f} s")
    print(f"Speedup:        {serial_time / threaded_time:.1f}x")
    print(f"Vehicles built: {Vehicle.total_built()}")


if __name__ == "__main__":
    main()
