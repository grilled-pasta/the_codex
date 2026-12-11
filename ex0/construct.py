#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    construct.py                                       :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/10 15:39:06 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/11 18:27:08 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import sys
import os
import site


def main() -> None:
    virtual = sys.prefix != sys.base_prefix
    print("LABORATORY STATUS:", end=" ")
    print("The laboratory is sealed"
          if virtual else "You are working in the open")
    print()
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {
        os.environ["VIRTUAL_ENV_PROMPT"]
        if virtual else "None detected"
        }")
    if virtual:
        print(f"Environment Path: {sys.prefix}")
        print()
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting\nthe global system.")
        print()
        print("Reagent installation path:")
        for site_package in site.getsitepackages():
            print(site_package)
    else:
        print()
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print("""
To seal the laboratory, run:
python3 -m venv lab_env
source lab_env/bin/activate\t# On Unix
lab_env\\Scripts\\activate\t# On Windows
              """)
        print("Then run this program again.")


if __name__ == "__main__":
    main()
