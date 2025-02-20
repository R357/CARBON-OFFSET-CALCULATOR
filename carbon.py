import json
from datetime import datetime

class CarbonFootprintCalculator:
    def __init__(self):
        # Emission factors (kg CO2 per unit)
        self.ELECTRICITY_FACTOR = 0.233   # per kWh
        self.NATURAL_GAS_FACTOR = 0.185   # per kWh
        self.CAR_FACTOR = 0.404           # per mile
        self.FLIGHT_FACTOR = 0.255        # per mile

    def calculate_home_emissions(self, monthly_electricity, monthly_gas):
        """Calculate yearly emissions from home energy usage."""
        yearly_electricity = monthly_electricity * 12
        yearly_gas = monthly_gas * 12
        electricity_emissions = yearly_electricity * self.ELECTRICITY_FACTOR
        gas_emissions = yearly_gas * self.NATURAL_GAS_FACTOR
        return electricity_emissions + gas_emissions

    def calculate_transport_emissions(self, car_miles, flight_miles):
        """Calculate yearly emissions from transport."""
        car_emissions = car_miles * self.CAR_FACTOR
        flight_emissions = flight_miles * self.FLIGHT_FACTOR
        return car_emissions + flight_emissions

    def get_offset_recommendations(self, total_emissions):
        """Provide offset recommendations based on emissions."""
        return [
            {
                "action": "Plant trees",
                "impact": f"Plant {int(total_emissions / 48)} trees per year",
                "description": "One tree absorbs ~48 kg CO2/year."
            },
            {
                "action": "Switch to renewable energy",
                "impact": "Reduce home energy emissions by up to 70%",
                "description": "Install solar panels or opt for green energy providers."
            },
            {
                "action": "Improve home insulation",
                "impact": "Cut heating/cooling emissions by 15–20%",
                "description": "Upgrade windows, doors, and wall insulation."
            },
            {
                "action": "Use public transport",
                "impact": "Reduce transport emissions by 30–60%",
                "description": "Opt for buses, trains, or carpooling."
            }
        ]

    def save_results(self, results, filename="carbon_footprint_history.json"):
        """Save calculation results with a timestamp."""
        data = []
        try:
            with open(filename, "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            pass  # First run, file doesn't exist yet

        data.append(results)

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)


def get_float_input(prompt):
    """Get a validated float input from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    calculator = CarbonFootprintCalculator()

    print("\n🌱 Carbon Footprint Calculator 🌱")
    print("=" * 35)

    # User inputs
    electricity = get_float_input("Enter monthly electricity usage (kWh): ")
    natural_gas = get_float_input("Enter monthly natural gas usage (kWh): ")
    car_miles = get_float_input("Enter annual car mileage: ")
    flight_miles = get_float_input("Enter annual flight mileage: ")

    # Calculations
    home_emissions = calculator.calculate_home_emissions(electricity, natural_gas)
    transport_emissions = calculator.calculate_transport_emissions(car_miles, flight_miles)
    total_emissions = home_emissions + transport_emissions

    # Display results in kg and tons
    print("\n📊 Your Carbon Footprint Results")
    print("=" * 35)
    print(f"Home Energy Emissions: {home_emissions:.2f} kg CO2/year ({home_emissions/1000:.2f} tons)")
    print(f"Transport Emissions : {transport_emissions:.2f} kg CO2/year ({transport_emissions/1000:.2f} tons)")
    print(f"Total Carbon Footprint: {total_emissions:.2f} kg CO2/year ({total_emissions/1000:.2f} tons)")

    # Recommendations
    print("\n💡 Offset Recommendations")
    print("=" * 35)
    for i, rec in enumerate(calculator.get_offset_recommendations(total_emissions), 1):
        print(f"\n{i}. {rec['action']}")
        print(f"   Impact: {rec['impact']}")
        print(f"   How: {rec['description']}")

    # Save results with timestamp
    results_data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "home_emissions_kg": home_emissions,
        "transport_emissions_kg": transport_emissions,
        "total_emissions_kg": total_emissions
    }
    calculator.save_results(results_data)
    print("\n✅ Results saved to 'carbon_footprint_history.json' for tracking.\n")


if __name__ == "__main__":
    main()
