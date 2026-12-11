#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    loading.py                                         :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/11 21:00:00 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/11 23:43:21 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import importlib.util
import os


DESCRIPTIONS = {
        "numpy": "Numerical computation ready",
        "pandas": "Data manipulation ready"
        }


def main() -> None:
    print("REAGENT STATUS:", "Loading reagents...\n")
    print("Checking dependencies:")
    requirements_path = os.path.join(
            os.path.dirname(__file__),
            "requirements.txt"
            )
    all_installed = True
    with open(requirements_path, 'r') as pip_deps:
        for dep in pip_deps:
            dep = dep.strip()
            if importlib.util.find_spec(dep):
                try:
                    module = importlib.import_module(dep)
                    print(f" [OK] {dep} ({module.__version__})", end="")
                    if dep in DESCRIPTIONS:
                        print(" -", DESCRIPTIONS[dep])
                except ImportError:
                    print(f" [KO] {dep}")
            else:
                print(f" [KO] {dep}")
                all_installed = False
    if all_installed:
        print("\npip vs Poetry:")
        print("  requirements.txt declares what to install;" +
              "pip resolves it at install time.")
        print("  pyproject.toml declares the same constraints," +
              " and Poetry pins the resolved")
        print("  versions in poetry.lock so every install is identical.")
        print("\nAll reagents present and accounted for.")
    else:
        print("")


if __name__ == "__main__":
    main()
