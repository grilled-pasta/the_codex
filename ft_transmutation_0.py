#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_transmutation_0.py                              :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 01:32:46 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 01:35:59 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import alchemy.transmutation.recipes

if __name__ == "__main__":
    print((
        "=== Transmutation 0 ==="
        "\nUsing file alchemy/transmutation/recipes.py directly"
        "\nTesting lead to gold: "
        f"{alchemy.transmutation.recipes.lead_to_gold()}"
        ))
