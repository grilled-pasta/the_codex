#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    ft_kaboom_0.py                                     :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 02:03:27 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 03:29:18 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

from alchemy.grimoire.light_spellbook import light_spell_record

if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    args = [
            ("Fantasy", "Earth, wind and air"),
            ("Frozen", "Ice and cold")
            ]
    for arg in args:
        print(f"Testing record light spell: {
            light_spell_record(*arg)}")
