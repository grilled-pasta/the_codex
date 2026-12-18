# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    light_spellbook.py                                 :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 01:42:50 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:42:20 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from alchemy.grimoire.light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    _, is_valid = validate_ingredients(ingredients)
    return (
            f"Spell {"NOT " if is_valid == "INVALID" else ""}recorded: "
            f"{spell_name} ({ingredients} - {is_valid})"
            )
