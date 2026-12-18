# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    potions.py                                         :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/17 23:15:23 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:01:32 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from .elements import create_earth, create_air
import elements


def healing_potion() -> str:
    return (
            "Healing potion brewed with "
            f"{create_earth()!r} and "
            f"{create_air()!r}"
            )


def strength_potion() -> str:
    return (
            "Strength potion brewed with "
            f"{elements.create_fire()!r} and "
            f"{elements.create_water()!r}"
            )
