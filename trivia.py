"""Country Trivia CLI game by Rajiv Wallace."""

from __future__ import annotations

from modules.country_data import load_country_capital_data
from modules.game_functions import (
    GameMode,
    check_capital_answer,
    check_country_answer,
    exit_trivia,
    intro,
    is_back_command,
    prompt_capital,
    prompt_country,
    select_category,
    shuffle_pack,
)


def main() -> None:
    country_capital_data = load_country_capital_data()
    if not country_capital_data:
        print("No trivia questions found in the dataset.")
        return

    intro()
    exit_trivia()

    try:
        while True:
            choice = select_category()
            if choice is None:
                continue

            while True:
                country, capital = shuffle_pack(country_capital_data)[0]

                if choice is GameMode.CAPITALS:
                    answer = prompt_capital(country)
                    if is_back_command(answer):
                        break
                    check_capital_answer(answer, country, capital)
                    exit_trivia()
                elif choice is GameMode.COUNTRIES:
                    answer = prompt_country(capital)
                    if is_back_command(answer):
                        break
                    check_country_answer(answer, country, capital)
                    exit_trivia()
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing Country Trivia!")


if __name__ == "__main__":
    main()
