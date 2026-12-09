from __future__ import annotations

from enum import StrEnum
import random

from modules.country_data import CountryCapital

BACK_COMMAND = "0"


class GameMode(StrEnum):
    CAPITALS = "1"
    COUNTRIES = "2"


def intro() -> None:
    print(
        "\nWelcome to Country Trivia!\n"
        "A Trivia Game designed and built by Rajiv Wallace."
    )


def exit_trivia() -> None:
    print(
        "\nTo exit the game, press Ctrl+C.\n"
        f"To go back to Main Menu, type '{BACK_COMMAND}' and press 'Enter'.\n"
    )


def is_back_command(user_input: str) -> bool:
    return user_input.strip() == BACK_COMMAND


def shuffle_pack(country_data: list[CountryCapital]) -> list[CountryCapital]:
    if not country_data:
        raise ValueError("Country trivia dataset is empty.")
    return random.sample(country_data, len(country_data))


def select_category() -> GameMode | None:
    prompt = input(
        "Main Menu\n\n"
        f"To guess capitals, type '{GameMode.CAPITALS}'.\n"
        f"To guess countries, type '{GameMode.COUNTRIES}'.\n"
    ).strip()

    if prompt == GameMode.CAPITALS:
        print("\nLet's start guessing capitals!\n")
        return GameMode.CAPITALS
    if prompt == GameMode.COUNTRIES:
        print("\nLet's start guessing countries!\n")
        return GameMode.COUNTRIES

    print(f"\nYou must type {GameMode.CAPITALS} or {GameMode.COUNTRIES} to continue!")
    return None


def prompt_capital(country: str) -> str:
    return input(f"What is the Capital City of {country}?\n")


def prompt_country(capital: str) -> str:
    return input(f"{capital} is the capital city of which country?\n")


def check_capital_answer(user_answer: str, country: str, capital: str) -> bool:
    if user_answer == capital:
        print("Correct!")
        return True
    print(f"Incorrect! The capital city of {country} is {capital}.")
    return False


def check_country_answer(user_answer: str, country: str, capital: str) -> bool:
    if user_answer == country:
        print("Correct!")
        return True
    print(f"Incorrect! {capital} is the capital city of {country}.")
    return False
