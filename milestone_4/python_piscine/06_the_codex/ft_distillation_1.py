import alchemy
import alchemy.potions


def main() -> None:
    print("=== Distillation 1 ===")
    print("Using: 'import alchemy' structure to access potions")
    print(
        "Testing strength_potion: "
        f"{alchemy.potions.strength_potion()}"
    )
    print(f"Testing heal alias: {alchemy.heal()}")


if __name__ == "__main__":
    main()
