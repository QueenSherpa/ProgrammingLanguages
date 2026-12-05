#include <iomanip>
#include <iostream>
#include <memory>
#include <sstream>
#include <string>
#include <typeinfo>
#include <vector>

class Drivable{
    public:
    virtual ~Drivable() = default;
    virtual std::string drive() const = 0;

};

class Floatable {
    public:
    virtual ~Floatable() = default;
    virtual std::string sail() const = 0;
};

class Flyable {
    public:
    virtual ~Flyable() = default;
    virtual std::string fly() const = 0;

};


class Vehicle {
    public:
        Vehicle(std::string name, int passengers)
            : name_(std::string(name)), passengers_(passengers){
            ++count_;
        }
    }
    virtual ~Vehicle() = default;

    const std::string& name() const { return name_;}

    virtual std::string move() const = 0;
    virtual std::string typeName() const = 0;

    std::string describe() const {
        std::ostream os;
        os <<typeName() << " '" << name_ << " ' (seats " << passengers_ << ")";
        return os.str();
    }

    static int totalBuilt() { return count_;}

    protected:
    std::string name_;
    int passengers_;

    private:
    static inline int count_ = 0;

};

class CAr : public virtual Vehicle, public Drivable {
    public:
    Car(const std::string& name, int passengers, int wheels = 4)
        : Vehicle(name, passengers), wheels_(wheels) {}
    
        std::string drive() const override {
            return name_ + " drives on " + std::to_string(wheels_) + " wheels";
        }
        std::string move() const override { return drive(); }
        std::string typeName() const override { return "Car"; }
    
    protected:
    int wheels_;
};

class Boat : public virtual Vehicle, public Floatable {
    public:
    Boat(const std::string& name, int passengers, std::string hull = "fiberglass")
        : Vehicle(name, passengers), hull_(std::move(hull)){}
    
    std::string sail() const override {
        return name_ + " sails with a " + hull_ + " hull ";
    }
    std::string move() const override { return sail();}
    std::string typeName() const override {return "Boat";}

    protected:
    std::string hull_;

};

class Plane : public virtual Vehicle, public Flyable {
    public:
    Plane(const std::string& name, int passengers, double wingspanM = 10.0)
        : Vehicle(name, passengers), wingspan_(wingspanM){}
    std::string fly() const override {
        std::ostringstream os;
        os << name_ << " flies with a " << wingspan_ << " m wingspan";
        return os.str();
    
    }
    std::string move() const override { return fly(); }
    std::string typeName() const override { return "Plane";}

    protected:
    double wingspan_;
};

class AmphibCar : public Car, public Boat {
    public:
    AmphibCar(const std::string& name, int passengers)
        : Vehicle(name, passengers), Car(name, passengers, 4), Boat(name, passengers, "steel") {}
    
    std::string move() const override { return drive() + ", then" + sail();}
    std::string typeName() const override { return "AmphibCar";}

};

class Seaplane : public Plane, public Floatable {
    public:
    Seaplane(const std::string& name, int passengers, double wingspanM)
        : Vehicle(name, passengers), Plane(name, passengers, wingspanM) {}
    
    std::string sail() const override { return name_ + " taxis accross the water on pontoons";}
    std::string move() const override { return sail() + ", then " + fly();}
    std::string typeName() const override { return "Seaplane";}

};


int main() {
    std::vector<std::unique_ptr<Vehicle>> fleet;
    fleet.push_back(std::make_unique<Car>("Civic", 5));
    fleet.push_back(std::make_unique<Boat>("Minnow", 6));
    fleet.push_back(std::make_unique<Plane>("Cessna", 4, 11.0));
    fleet.push_back(std::make_unique<AmphibCar>("Duck", 4));
    fleet.push_back(std::make_unique<Seaplane>("Otter", 10, 17.7));

    std::cout << "== Polymorphisim: every Vehicle can move() == \n";
    for (const auto& v : fleet)
        std::cout << " " << std::left << std::setw(40) << v->describe() << " -> "<< v->move() << "\n";
    
    std::cout << "\n== Interface checks (dynamic_cast) ==\n";
    for (const auto& v : fleet) {
        std::string caps;
        auto add = [&caps](const char* s) { caps += (caps.empty() ? "" : ", ") + std::string(s); };
        if (dynamic_cast<const Drivable*>(v.get()))  add("Drivable");
        if (dynamic_cast<const Floatable*>(v.get())) add("Floatable");
        if (dynamic_cast<const Flyable*>(v.get()))   add("Flyable");
        std::cout << "  " << std::setw(8) << v->name() << " implements " << caps << "\n";
    }

    std::cout << "\nVehicles built: " << Vehicle::totalBuilt()
              << " (Vehicle constructor ran once per object thanks to virtual inheritance)\n";

    std::cout << "\n== Diamond resolution (virtual inheritance) for AmphibCar ==\n";
    AmphibCar duck("Duck2", 4);
    const Vehicle* viaCar  = static_cast<const Car*>(&duck);
    const Vehicle* viaBoat = static_cast<const Boat*>(&duck);
    std::cout << "  Vehicle sub-object via Car:  " << viaCar  << "\n"
              << "  Vehicle sub-object via Boat: " << viaBoat << "\n"
              << "  Same object? " << std::boolalpha << (viaCar == viaBoat) << "\n";


    std::cout << "\n== Abstract classes can't be instantiated ==\n"
              << "  `Vehicle v(\"Generic\", 1);` is a COMPILE-TIME error, not a runtime one.\n";
    return 0;
}

