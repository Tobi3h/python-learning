class SpaceAge:
    orbital_periods = {
        "Mercury": 0.2408467,
        "Venus": 0.61519726,
        "Earth": 1.0,
        "Mars": 1.8808158,
        "Jupiter": 11.862615,
        "Saturn": 29.447498,
        "Uranus": 84.016846,
        "Neptune": 164.79132
    }
    def __init__(self, seconds):
        self.seconds = seconds
     
    def __getattr__(self, name):
        if name.startswith("on_"):
            planet = name[3:].title()  
            
            if planet in self.orbital_periods:
                def age():
                    return round(self.seconds /(31557600 * self.orbital_periods[planet]),2)
                return age
        raise AttributeError(f"{name} not found")      
                