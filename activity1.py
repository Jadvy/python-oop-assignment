"""
Activity 1: Design Your Own Class
- Base class: Device
- Subclasses: Smartphone, SuperPhone
- Features: constructors, inheritance, encapsulation (private attribute), simple polymorphism
"""
from __future__ import annotations

class Device:
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def info(self) -> str:
        return f"{self.model} ({self.brand})"

class Smartphone(Device):
    def __init__(self, brand: str, model: str, battery_health: int = 100):
        super().__init__(brand, model)
        # encapsulated attribute (name-mangled): discourage direct access
        self.__battery_health = max(0, min(100, int(battery_health)))

        # regular public attributes
        self.battery_percent = 100
        self.apps = []

    # Read-only property to expose encapsulated state safely
    @property
    def battery_health(self) -> int:
        return self.__battery_health

    # Setter method with validation (encapsulation)
    def service_battery(self, new_health: int) -> None:
        if not isinstance(new_health, int):
            raise TypeError("Battery health must be an integer 0..100")
        if not (0 <= new_health <= 100):
            raise ValueError("Battery health must be in 0..100")
        self.__battery_health = new_health

    def install(self, app: str) -> None:
        if app and app not in self.apps:
            self.apps.append(app)

    def charge(self, amount: int = 10) -> None:
        self.battery_percent = min(100, self.battery_percent + max(0, amount))
        # simple wear model: heavy charging improves state a bit for demo
        if self.battery_percent > 95 and self.__battery_health < 100:
            self.__battery_health = min(100, self.__battery_health + 1)

    # polymorphic method (can be overridden in subclasses)
    def mode(self) -> str:
        return "Standard"

    def __str__(self) -> str:
        return f"{self.info()} - battery {self.battery_health}%"

class SuperPhone(Smartphone):
    def __init__(self, brand: str, model: str, battery_health: int = 100, ai_mode: bool = True):
        super().__init__(brand, model, battery_health)
        self.ai_mode = ai_mode

    def mode(self) -> str:
        return "AI-Boost" if self.ai_mode else "Standard"

    def toggle_ai(self) -> None:
        self.ai_mode = not self.ai_mode

    def __str__(self) -> str:
        return f"SuperPhone '{self.model}' ({self.brand}) - AI mode: {'ON' if self.ai_mode else 'OFF'}"

def demo():
    phone = Smartphone("Apple", "iPhone 15", battery_health=92)
    print(phone)  # uses __str__

    print("Charging... ", end="")
    phone.charge(5)
    print(f"battery {phone.battery_percent}%")

    phone.install("Maps")
    phone.install("Mail")
    print("Installed apps:", ", ".join(phone.apps))

    # Encapsulation: safe update via method
    phone.service_battery(95)
    print("Serviced battery ->", phone.battery_health, "%")

    pro = SuperPhone("NovaTech", "Falcon X", battery_health=98, ai_mode=True)
    print(pro)
    print("Mode:", pro.mode())
    pro.toggle_ai()
    print("Mode after toggle:", pro.mode())

if __name__ == "__main__":
    demo()