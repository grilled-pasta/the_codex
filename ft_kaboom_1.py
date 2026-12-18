#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_kaboom_1.py                                     :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 02:18:57 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 02:41:21 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

if __name__ == "__main__":
    print((
        "=== Kaboom 1 ==="
        "\nAccess to alchemy/grimoire/dark-spellbook.py directly"
        "\nTest import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION"
        ))
    # try:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    args = [
            ("Fantasy", "Earth, wind and air"),
            ("Frozen", "Ice and cold")
            ]
    for arg in args:
        print(f"Testing record dark spell: {dark_spell_record(*arg)}")
    # except ImportError as e:
    #     print(e)
