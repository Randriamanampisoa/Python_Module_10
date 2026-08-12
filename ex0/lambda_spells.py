#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   lambda_spells.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fanilran <fanilran@student.42.fr>            +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/11 07:42:10 by fanilran            #+#    #+#            #
#   Updated: 2026/08/12 14:26:01 by fanilran           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        artifacts, key=lambda artifacts: artifacts["power"], reverse=True
    )


def power_filter(
        mages: list[dict[str, Any]], min_power: int
        ) -> list[dict[str, Any]]:
    return list(filter(lambda mages: mages["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    the_max = max(mages, key=lambda x: x["power"])["power"]
    the_min = min(mages, key=lambda x: x["power"])["power"]
    the_sum = sum(x["power"] for x in mages)
    avg_power = round(the_sum / len(mages), 2)
    return {
        "max_power": the_max,
        "min_power": the_min,
        "avg_power": avg_power
    }


def main() -> None:
    art = [
        {"name": "Light Prism", "power": 63, "type": "focus"},
        {"name": "Fire Staff", "power": 111, "type": "weapon"},
        {"name": "Ice Wand", "power": 69, "type": "relic"}
    ]
    sorte = artifact_sorter(art)
    print("Testing artifact sorter...")
    for artifact in sorte:
        print(artifact)
    print()
    print("Testing artifact filter...")
    filte = power_filter(art, 65)
    for filtered_art in filte:
        print(filtered_art)
    print()
    print("Testing spell transformer...")
    speels = ["fireball", "heal", "shield"]
    transform = spell_transformer(speels)
    for spell in transform:
        print(spell)
    print()
    print("statistic...")
    stats = mage_stats(art)
    print(f"Most powerful mage's power level: {stats['max_power']}")
    print(f"Least powerful mage's power level: {stats['min_power']}")
    print(f"Average power level: {stats['avg_power']}")


if __name__ == "__main__":
    main()
