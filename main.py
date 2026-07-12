def main():
    print("Hello from pp!")
    volvo: Car = Car('Volvo', 200)
    volvo.drive()
    volvo.get_info()
    print(type(Car))
    print(type(volvo))

    if isinstance(volvo, Car):
        print('volvo is an instance Car')
    
    if type(volvo) is Car:
        print('volvo is type Car')

class Car: 
    def __init__(self, brand: str, horspower: int) -> None:
        self.brand = brand
        self.horsepower = horspower

    def drive(self) -> None:
        print(f'{self.brand} is driving!')

    def get_info (self) -> None:
        print(f'{self.brand}  with {self.horsepower} horsepower')

if __name__ == "__main__":
    main()
