from enum import Enum
from typing import List, Tuple, Union


class PlanetType(Enum):
    """Перелік типів планет."""
    TERRESTRIAL = "Terrestrial (Земної групи)"
    JOVIAN = "Jovian (Газовий гігант)"


class Planet:
    """Клас, що описує окрему планету."""

    def __init__(
        self,
        name: str,
        planet_type: PlanetType,
        mass: float,
        orbital_velocity: float,
        mean_temperature: float,
        length_of_day: float,
        distance_from_sun: float,
    ) -> None:
        self.name = name
        self.planet_type = planet_type
        self.mass = mass                            # кг
        self.orbital_velocity = orbital_velocity    # км/с
        self.mean_temperature = mean_temperature    # °C
        self.length_of_day = length_of_day          # годин
        self.distance_from_sun = distance_from_sun  # млн км

    def __del__(self) -> None:
        # Перевірка наявності атрибута на випадок помилки під час ініціалізації
        if hasattr(self, "_name"):
            print(f"[Деструктор] Об'єкт планети '{self._name}' видалено з пам'яті.")

    # --- Функції доступу (Getters & Setters) ---

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Назва планети не може бути порожньою.")
        self._name = value.strip()

    @property
    def planet_type(self) -> PlanetType:
        return self._planet_type

    @planet_type.setter
    def planet_type(self, value: PlanetType) -> None:
        if not isinstance(value, PlanetType):
            raise TypeError("Тип планети має бути екземпляром PlanetType.")
        self._planet_type = value

    @property
    def mass(self) -> float:
        return self._mass

    @mass.setter
    def mass(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Маса планети має бути додатним числом.")
        self._mass = float(value)

    @property
    def orbital_velocity(self) -> float:
        return self._orbital_velocity

    @orbital_velocity.setter
    def orbital_velocity(self, value: float) -> None:
        if value < 0:
            raise ValueError("Орбітальна швидкість не може бути від'ємною.")
        self._orbital_velocity = float(value)

    @property
    def mean_temperature(self) -> float:
        return self._mean_temperature

    @mean_temperature.setter
    def mean_temperature(self, value: float) -> None:
        self._mean_temperature = float(value)

    @property
    def length_of_day(self) -> float:
        return self._length_of_day

    @length_of_day.setter
    def length_of_day(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Тривалість дня має бути додатною.")
        self._length_of_day = float(value)

    @property
    def distance_from_sun(self) -> float:
        return self._distance_from_sun

    @distance_from_sun.setter
    def distance_from_sun(self, value: float) -> None:
        if value < 0:
            raise ValueError("Відстань від Сонця не може бути від'ємною.")
        self._distance_from_sun = float(value)

    # --- Виведення інформації на екран ---

    def display_info(self) -> None:
        print(self)

    def __str__(self) -> str:
        return (
            f"Планета: {self._name:<10} | Тип: {self._planet_type.name:<11} | "
            f"Маса: {self._mass:.3e} кг | Орб. швидкість: {self._orbital_velocity:>5.2f} км/с | "
            f"Темп.: {self._mean_temperature:>6.1f} °C | День: {self._length_of_day:>6.1f} год | "
            f"Відстань від Сонця: {self._distance_from_sun:>6.1f} млн км"
        )

    def __repr__(self) -> str:
        return (
            f"Planet(name={self._name!r}, planet_type={self._planet_type!r}, "
            f"mass={self._mass!r}, orbital_velocity={self._orbital_velocity!r}, "
            f"mean_temperature={self._mean_temperature!r}, length_of_day={self._length_of_day!r}, "
            f"distance_from_sun={self._distance_from_sun!r})"
        )


class Planetary:
    """Клас, що представляє планетарну систему з набором планет."""

    def __init__(self, system_name: str, planets: List[Planet] | None = None) -> None:
        self.system_name = system_name
        self._planets: List[Planet] = []
        if planets is not None:
            for planet in planets:
                self.add_planet(planet)

    def __del__(self) -> None:
        if hasattr(self, "_system_name"):
            print(f"[Деструктор] Планетарну систему '{self._system_name}' видалено.")

    # --- Функції доступу та керування колекцією ---

    @property
    def system_name(self) -> str:
        return self._system_name

    @system_name.setter
    def system_name(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Назва системи не може бути порожньою.")
        self._system_name = value.strip()

    @property
    def planets(self) -> List[Planet]:
        return list(self._planets)

    def add_planet(self, planet: Planet) -> None:
        if not isinstance(planet, Planet):
            raise TypeError("Можна додавати лише об'єкти класу Planet.")
        self._planets.append(planet)

    def remove_planet(self, planet_name: str) -> bool:
        for planet in self._planets:
            if planet.name.lower() == planet_name.lower():
                self._planets.remove(planet)
                return True
        return False

    # --- Виведення інформації ---

    def display_all(self) -> None:
        print(f"\n=== Планетарна система: {self._system_name} (кількість планет: {len(self._planets)}) ===")
        if not self._planets:
            print("Список планет порожній.")
            return
        for idx, planet in enumerate(self._planets, start=1):
            print(f"{idx}. {planet}")

    def __repr__(self) -> str:
        return f"Planetary(system_name={self._system_name!r}, planets={self._planets!r})"

    # --- Спеціальні методи за варіантом ---

    def sort_by_length_of_day(self, reverse: bool = False) -> None:
        """Сортує планети системи за тривалістю світлового дня на місці."""
        self._planets.sort(key=lambda planet: planet.length_of_day, reverse=reverse)

    @staticmethod
    def findDistanceBetween(planetA: Planet, planetB: Planet) -> float:
        """Обчислює середню відстань між орбітами двох планет (у млн км)."""
        if not isinstance(planetA, Planet) or not isinstance(planetB, Planet):
            raise TypeError("Обидва аргументи мають бути об'єктами класу Planet.")
        return abs(planetA.distance_from_sun - planetB.distance_from_sun)

    @staticmethod
    def findAverageMass(*planets: Union[Planet, List[Planet], Tuple[Planet, ...]]) -> float:
        """
        Знаходить середню масу серед заданих планет (у кг).
        Приймає як довільну кількість аргументів Planet, так і список/кортеж планет.
        """
        planet_list: List[Planet] = []
        for item in planets:
            if isinstance(item, (list, tuple)):
                for elem in item:
                    if not isinstance(elem, Planet):
                        raise TypeError("Усі елементи списку чи кортежу мають бути об'єктами класу Planet.")
                    planet_list.append(elem)
            elif isinstance(item, Planet):
                planet_list.append(item)
            else:
                raise TypeError("Аргументи мають бути об'єктами Planet або списком/кортежем Planet.")

        if not planet_list:
            raise ValueError("Не передано жодної планети для обчислення середньої маси.")

        total_mass = sum(planet.mass for planet in planet_list)
        return total_mass / len(planet_list)


def run_tests() -> None:
    """Базові перевірки крайових випадків (edge cases)."""
    # 1. Порожня система та очищення пробілів у назві
    empty_sys = Planetary("  Порожня система  ")
    assert empty_sys.system_name == "Порожня система"
    assert empty_sys.planets == []

    # Захист від мутації внутрішнього списку ззовні
    external_ref = empty_sys.planets
    external_ref.append("не планета")  # type: ignore
    assert empty_sys.planets == []

    # 2. Перевірка валідації в __init__ та сеттерах
    try:
        Planetary("   ")
        assert False, "Мав спрацювати ValueError для порожньої назви системи"
    except ValueError:
        pass

    try:
        Planetary("Тест", ["не планета"])  # type: ignore
        assert False, "Мав спрацювати TypeError для невалідного об'єкта в списку"
    except TypeError:
        pass

    p1 = Planet("Альфа", PlanetType.TERRESTRIAL, 10.0, 20.0, 15.0, 24.0, 100.0)
    p2 = Planet("Бета", PlanetType.JOVIAN, 30.0, 10.0, -50.0, 24.0, 300.0)
    p3 = Planet("Гамма", PlanetType.TERRESTRIAL, 20.0, 15.0, 0.0, 12.0, 200.0)

    try:
        p1.mass = -5
        assert False, "Мав спрацювати ValueError для від'ємної маси"
    except ValueError:
        pass

    # 3. Змішані форми аргументів та валідація елементів у findAverageMass
    assert Planetary.findAverageMass(p1, [p2, p3]) == 20.0
    try:
        Planetary.findAverageMass(p1, [1, 2])  # type: ignore
        assert False, "Мав спрацювати TypeError для [1, 2]"
    except TypeError:
        pass

    # 4. Стабільність та напрямок сортування
    sys = Planetary("Тестова", [p1, p2, p3])
    sys.sort_by_length_of_day()
    # p3 має день