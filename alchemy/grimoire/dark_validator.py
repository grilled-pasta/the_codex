# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    dark_validator.py                                  :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 02:20:15 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:39:26 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> list[str]:
    allowed = dark_spell_allowed_ingredients()
    for ingredient in ingredients.lower().split(" "):
        if ingredient in allowed:
            return [ingredients, "VALID"]
    return [ingredients, "INVALID"]
