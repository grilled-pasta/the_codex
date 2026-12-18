# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    light_validator.py                                 :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 01:44:36 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:45:31 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

def validate_ingredients(ingredients: str) -> list[str]:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    for ingredient in ingredients.lower().split(" "):
        if ingredient in allowed:
            return [ingredients, "VALID"]
    return [ingredients, "INVALID"]
