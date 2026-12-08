"use strict";

class Vehicle {
  static #count = 0;   // private static field
  #name;               // private instance fields: really private
  #passengers;

  constructor(name, passengers) {
    if (new.target === Vehicle) {
      throw new TypeError("Vehicle is abstract and cannot be instantiated");
    }
    this.#name = name;
    this.#passengers = passengers;
    Vehicle.#count++;
  }

  get name() { return this.#name; }              // read-only getter

  move() {                                       // "abstract": checked at runtime
    throw new Error(`${this.constructor.name} must implement move()`);
  }

  describe() {
    return `${this.constructor.name} '${this.#name}' (seats ${this.#passengers})`;
  }

  static totalBuilt() { return Vehicle.#count; }
}

// ---------------------------------------------------------------------------
// "Interfaces" as mixins.
// ---------------------------------------------------------------------------
function makeInterface(label, methodName, defaultImpl) {
  const tag = Symbol(label);
  const mixin = (Base) => {
    const Mixed = class extends Base {
      constructor(...args) {
        super(...args);
        this[tag] = true;
      }
      [methodName]() { return defaultImpl.call(this); }
    };
    Object.defineProperty(Mixed, "name", { value: `${label}<${Base.name}>` });
    return Mixed;
  };
  // `obj instanceof Drivable` checks the tag.
  Object.defineProperty(mixin, Symbol.hasInstance, { value: (obj) => obj?.[tag] === true });
  Object.defineProperty(mixin, "name", { value: label });
  return mixin;
}

const Drivable  = makeInterface("Drivable",  "drive", function () { return `${this.name} drives`; });
const Floatable = makeInterface("Floatable", "sail",  function () { return `${this.name} floats`; });
const Flyable   = makeInterface("Flyable",   "fly",   function () { return `${this.name} flies`; });

// ---------------------------------------------------------------------------
// concrete classes-> single inheritance and mixins
// ---------------------------------------------------------------------------
class Car extends Drivable(Vehicle) {
  constructor(name, passengers, wheels = 4) {
    super(name, passengers);
    this.wheels = wheels;
  }
  drive() { return `${this.name} drives on ${this.wheels} wheels`; }
  move()  { return this.drive(); }
}

class Boat extends Floatable(Vehicle) {
  constructor(name, passengers, hull = "fiberglass") {
    super(name, passengers);
    this.hull = hull;
  }
  sail() { return `${this.name} sails with a ${this.hull} hull`; }
  move() { return this.sail(); }
}

class Plane extends Flyable(Vehicle) {
  constructor(name, passengers, wingspanM = 10.0) {
    super(name, passengers);
    this.wingspan = wingspanM;
  }
  fly()  { return `${this.name} flies with a ${this.wingspan} m wingspan`; }
  move() { return this.fly(); }
}

// ---------------------------------------------------------------------------
// "Multiple inheritance"
// AmphibiousCar can't go beyond both Car and Boat. It extends Car and adds the
// Floatable mixin. Boat's sail() logic isnt inherited, so its here again
// ---------------------------------------------------------------------------
class AmphibiousCar extends Floatable(Car) {
  constructor(name, passengers) {
    super(name, passengers, 4);
    this.hull = "steel";
  }
  sail() { return `${this.name} sails with a ${this.hull} hull`; }
  move() { return `${this.drive()}, then ${this.sail()}`; }
}

class Seaplane extends Floatable(Plane) {
  sail() { return `${this.name} taxis across the water on pontoons`; }
  move() { return `${this.sail()}, then ${this.fly()}`; }
}



function main() {
  const fleet = [
    new Car("Civic", 5),
    new Boat("Minnow", 6),
    new Plane("Cessna", 4, 11.0),
    new AmphibiousCar("Duck", 4),
    new Seaplane("Otter", 10, 17.7),
  ];

  console.log("== Polymorphism: every Vehicle can move() ==");
  for (const v of fleet) console.log(`  ${v.describe().padEnd(40)} -> ${v.move()}`);

  console.log("\n== Interface checks (instanceof via Symbol.hasInstance) ==");
  for (const v of fleet) {
    const caps = [Drivable, Floatable, Flyable].filter((i) => v instanceof i).map((i) => i.name);
    console.log(`  ${v.name.padEnd(8)} implements ${caps.join(", ")}`);
  }

  console.log("\n== Prototype chain for AmphibiousCar (linear, no diamond) ==");
  const chain = [];
  for (let p = AmphibiousCar; p && p !== Function.prototype; p = Object.getPrototypeOf(p)) {
    chain.push(p.name || "(mixin)");
  }
  console.log("  " + chain.join(" -> "));
  console.log(`  Duck instanceof Boat? ${fleet[3] instanceof Boat}  (it only *acts* like one)`);

  console.log(`\nVehicles built: ${Vehicle.totalBuilt()}`);

  console.log("\n== Abstract classes can't be instantiated ==");
  try {
    new Vehicle("Generic", 1);
  } catch (e) {
    console.log(`  ${e.name}: ${e.message}`);
  }

  console.log("\n== Private fields are truly private ==");
  console.log(`  fleet[0].name = ${fleet[0].name}; fleet[0]["#name"] = ${fleet[0]["#name"]}`);
}

main();
