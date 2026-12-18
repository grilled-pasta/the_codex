# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    dark_spellbook.py                                  :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 02:21:12 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:39:06 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    _, is_valid = validate_ingredients(ingredients)
    return (
            f"Spell {"NOT " if is_valid == "INVALID" else ""}recorded: "
            f"{spell_name} ({ingredients} - {is_valid})"
            )
