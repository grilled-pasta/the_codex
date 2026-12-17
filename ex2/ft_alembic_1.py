#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_alembic_1.py                                    :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/17 22:12:06 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/17 22:41:16 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import alchemy


if __name__ == "__main__":
    print((
        "=== Alembic 1 ==="
        "\nAccessing the alchemy module using 'import alchemy'"
        "\nTesting create_air: "
        f"{alchemy.create_air()}"
        "\nNow show that not all functions can be reached"
        "\nThis will return an exception!"
        "\nTesting the hidden create_earth: "
        ), end="")
    print(alchemy.create_earth())
