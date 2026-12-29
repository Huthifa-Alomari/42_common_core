from ex0 import AquaFactory, CreatureFactory, FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    AggressiveStrategy,
    BattleStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            first_factory, first_strategy = opponents[i]
            second_factory, second_strategy = opponents[j]

            first_creature = first_factory.create_base()
            second_creature = second_factory.create_base()

            print("- Battle *")
            print(first_creature.describe())
            print("vs.")
            print(second_creature.describe())
            print("now fight!")

            try:
                first_actions = first_strategy.act(first_creature)
                second_actions = second_strategy.act(second_creature)
            except InvalidStrategyError as exc:
                print(f"Battle error, aborting tournament: {exc}")
                return

            for line in first_actions:
                print(line)
            for line in second_actions:
                print(line)


def format_label(factory_name: str, strategy: BattleStrategy) -> str:
    strategy_name = type(strategy).__name__.replace("Strategy", "")
    return f"({factory_name}+{strategy_name})"


def run_tournament(
    title: str,
    entries: list[tuple[str, CreatureFactory, BattleStrategy]],
) -> None:
    labels = ", ".join(
        format_label(name, strat) for name, _, strat in entries
    )
    print(title)
    print(f"[ {labels} ]")
    battle([(factory, strat) for _, factory, strat in entries])


def main() -> None:
    flame = FlameFactory()
    aqua = AquaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()

    run_tournament(
        "Tournament 0 (basic)",
        [
            ("Flameling", flame, normal),
            ("Healing", healing, defensive),
        ],
    )
    run_tournament(
        "Tournament 1 (error)",
        [
            ("Flameling", flame, aggressive),
            ("Healing", healing, defensive),
        ],
    )
    run_tournament(
        "Tournament 2 (multiple)",
        [
            ("Aquabub", aqua, normal),
            ("Healing", healing, defensive),
            ("Transform", transform, aggressive),
        ],
    )


if __name__ == "__main__":
    main()
