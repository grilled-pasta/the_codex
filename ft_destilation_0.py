#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_destilation_0.py                                :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/17 23:49:11 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 01:29:15 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from alchemy.potions import healing_potion, strength_potion


if __name__ == "__main__":
    print((
            "=== Destilation 0 ==="
            "\nDirect access to alchemy/potions.py"
            f"\nTesting strength_potion: {strength_potion()}"
            f"\nTesting healing_potion: {healing_potion()}"
            ))
