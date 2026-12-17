#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_alembic_0.py                                    :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/17 22:10:12 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/17 22:44:13 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import elements

if __name__ == "__main__":
    print((
        "=== Alembic 0 ==="
        "\nUsing 'import ...' structure to access elements.py"
        ))
    print(f"Testing create_fire: {elements.create_fire()}\n")
