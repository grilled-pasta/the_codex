# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    recipes.py                                         :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 01:30:14 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 01:38:29 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from elements import create_fire
from ..elements import create_air


def lead_to_gold() -> str:
    return (
            "Recipe transmuting Lead to Gold: brew "
            f"{create_air()!r} mixed with {create_fire()!r}"
            )
