# OOP Assignment

Two small Python programs that cover class design, constructors, inheritance, encapsulation, and polymorphism.

## What to submit
Push **all files** to your public GitHub repository and share the repo link.

```
.
├── README.md
├── .gitignore
├── requirements.txt
└── src
    ├── activity1.py   # Design your own class (+ inheritance, encapsulation)
    └── activity2.py   # Polymorphism challenge (vehicles)
```

## How to run
Use Python 3.9+.

```bash
python src/activity1.py
python src/activity2.py
```

## Activity 1: Design Your Own Class
Example: Smartphone model with a base class `Device` and subclass `Smartphone`. 
- Uses a constructor to set unique values.
- Shows encapsulation (private `__battery_health` with a safe setter).
- Adds a second subclass `SuperPhone` to show inheritance/polymorphism.

Expected snippet:
```
iPhone 15 (Apple) - battery 92%
Charging... battery 97%
SuperPhone 'Falcon X' (NovaTech) - AI mode: ON
```

## Activity 2: Polymorphism Challenge
A base class `Vehicle` with a `move()` method that each subclass implements differently.

Expected snippet:
```
Car: Driving
Plane: Flying
Bicycle: Pedaling
Boat: Sailing
```

## Suggested repo details
- **Name:** `python-oop-assignment`
- **Description:** `OOP assignment covering classes, constructors, encapsulation, inheritance, and polymorphism.`

## Git commands
```bash
git init
git add .
git commit -m "Add OOP assignment: classes, encapsulation, inheritance, polymorphism"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```