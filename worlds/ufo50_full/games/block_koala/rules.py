from typing import TYPE_CHECKING

from BaseClasses import Region
from worlds.generic.Rules import set_rule

if TYPE_CHECKING:
    from ... import UFO50World

gate_start_bottom_left = "Block Koala - Start Gate"
gate_bottom_left_mid_left = "Block Koala - Bottom Left Gate"
gate_mid_left_bottom_right = "Block Koala - Centre Gate"
gate_mid_left_top = "Block Koala - Mid Left Gate"
gate_bottom_right_boss = "Block Koala - Boss Gate"
gate_mid_right_top = "Block Koala - Top Right Gates"

def create_rules(world: "UFO50World", regions: dict[str, Region]) -> None:
    player = world.player

    regions["Menu"].connect(regions["Start"])

    # every gate opens both ways: holding its item lets you cross in either direction
    gate_edges: list[tuple[str, str, str]] = [
        ("Start", "Bottom Left", gate_start_bottom_left),
        ("Bottom Left", "Mid Left", gate_bottom_left_mid_left),
        ("Mid Left", "Bottom Right", gate_mid_left_bottom_right),
        ("Mid Left", "Top", gate_mid_left_top),
        ("Bottom Right", "Boss", gate_bottom_right_boss),
        ("Bottom Right", "Mid Right", gate_mid_right_top),
        ("Mid Right", "Top", gate_mid_right_top),
    ]
    for a, b, gate in gate_edges:
        regions[a].connect(regions[b], rule=lambda state, g=gate: state.has(g, player))
        regions[b].connect(regions[a], rule=lambda state, g=gate: state.has(g, player))


    set_rule(world.get_location("Block Koala - Gift"), rule=lambda state: True)

    # Gold Goal: Access Boss region (Level 50)
    set_rule(world.get_location("Block Koala - Gold"), rule=lambda state: True)

    # Cherry location: complete all 50 levels (access to all regions)
    all_gates = [
        gate_start_bottom_left,
        gate_bottom_left_mid_left,
        gate_mid_left_bottom_right,
        gate_mid_left_top,
        gate_mid_right_top,
        gate_bottom_right_boss,
    ]
    set_rule(world.get_location("Block Koala - Cherry"), rule=lambda state: state.has_all(all_gates, player))
