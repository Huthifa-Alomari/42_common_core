from .elements import create_air, create_earth
from elements import create_water, create_fire


def healing_potion() -> str:
    return f"Healing potion brewed with `{create_earth()}` and `{create_air()}"


def strength_potion() -> str:
    return (
           f"strength potion brewed with `{create_fire()}` "
           f"and `{create_water()}"
    )
