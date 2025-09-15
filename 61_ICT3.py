class LowSalaryException(Exception):
    def __init__(self, message="Salary too low to view car details."):
        self.message = message
        super().__init__(self.message)

class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.brand = brand
        self.model = model
        self.price = price
        self.fuel_type = fuel_type
        self.transmission = transmission
        self.color = color

    def display_details(self):
        return (f"Brand: {self.brand}, Model: {self.model}, Price: ₹{self.price}, "
                f"Fuel Type: {self.fuel_type}, Transmission: {self.transmission}, Color: {self.color}")

class Showroom:
    def __init__(self):
        self.inventory = []

    def view_available_cars(self):
        if not self.inventory:
            print("No cars available in the showroom.")
        else:
            print("Available Cars:")
            for i, car in enumerate(self.inventory):
                print(f"{i+1}. {car.model}")

    def display_car_details(self, model_name, user_salary):
        for car in self.inventory:
            if car.model.lower() == model_name.lower():
                if user_salary < 100000:
                    raise LowSalaryException()
                print("Car Details:")
                print(car.display_details())
                return
        print("Car not found in inventory.")

    def sell_car(self, model_name):
        for car in self.inventory:
            if car.model.lower() == model_name.lower():
                self.inventory.remove(car)
                print(f"{model_name} sold and removed from inventory.")
                return
        print("Car not found in inventory.")

    def buy_car(self, car):
        self.inventory.append(car)
        print(f"{car.model} added to inventory.")

def main():
    showroom = Showroom()

    # Adding some cars to start with
    showroom.buy_car(Car("Toyota", "Fortuner", 3200000, "Diesel", "Automatic", "White"))
    showroom.buy_car(Car("Honda", "City", 1200000, "Petrol", "Manual", "Red"))
    showroom.buy_car(Car("Hyundai", "Creta", 1500000, "Diesel", "Automatic", "Black"))

    while True:
        print("\n--- Car Showroom Management ---")
        print("1. View Available Cars")
        print("2. Display Car Details")
        print("3. Sell a Car")
        print("4. Buy a Car")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            showroom.view_available_cars()

        elif choice == '2':
            model = input("Enter car model name: ")
            try:
                salary = int(input("Enter your salary: ₹"))
                showroom.display_car_details(model, salary)
            except ValueError:
                print("Invalid input. Please enter a valid number for salary.")
            except LowSalaryException as e:
                print(e)

        elif choice == '3':
            model = input("Enter model name of the car to sell: ")
            showroom.sell_car(model)

        elif choice == '4':
            try:
                brand = input("Enter brand: ")
                model = input("Enter model: ")
                price = int(input("Enter price: ₹"))
                fuel = input("Enter fuel type: ")
                transmission = input("Enter transmission: ")
                color = input("Enter color: ")
                showroom.buy_car(Car(brand, model, price, fuel, transmission, color))
            except ValueError:
                print("Invalid price input.")

        elif choice == '5':
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()