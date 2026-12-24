"""This module represents region definitions for Trails in the Sky the 3rd"""

from typing import Callable, Optional

from worlds.tits_the_3rd.names.item_name import ItemName
from worlds.tits_the_3rd.names.region_name import RegionName
from BaseClasses import CollectionState, MultiWorld, Region


chapter_1_combat_regions = [
    RegionName.jade_corridor_expansion_area_2,
]

chapter_2_combat_regions = [
    RegionName.grancel_castle_basement,
]

# chapter_3_combat_regions = [
#     RegionName.regroup_area,
# ]


def create_region(multiworld: MultiWorld, player: int, name: str):
    """Create a region for Trails in the Sky the 3rd"""
    region = Region(name, player, multiworld)
    multiworld.regions.append(region)


def connect_region(multiworld: MultiWorld, player: int, from_region_name: str, to_region_name: str, rule: Optional[Callable[[CollectionState], bool]] = None):
    """Connect a region to another region for Trails in the Sky the 3rd"""
    from_region = multiworld.get_region(from_region_name, player)
    to_region = multiworld.get_region(to_region_name, player)
    from_region.connect(to_region, rule=rule)


def create_regions(multiworld: MultiWorld, player: int):
    """Define AP regions for Trails in the Sky the 3rd"""
    create_region(multiworld, player, RegionName.menu)
    create_region(multiworld, player, RegionName.warp_menu)
    create_region(multiworld, player, RegionName.lusitania)
    create_region(multiworld, player, RegionName.hermit_garden)

    create_region(multiworld, player, RegionName.level_90)
    create_region(multiworld, player, RegionName.level_90_kevin)
    create_region(multiworld, player, RegionName.level_90_ries)
    create_region(multiworld, player, RegionName.level_90_tita)
    create_region(multiworld, player, RegionName.level_90_julia)
    create_region(multiworld, player, RegionName.level_90_josette)
    create_region(multiworld, player, RegionName.level_90_mueller)
    create_region(multiworld, player, RegionName.level_90_joshua)
    create_region(multiworld, player, RegionName.level_90_kloe)
    create_region(multiworld, player, RegionName.level_90_olivier)
    create_region(multiworld, player, RegionName.level_90_zin)

    create_region(multiworld, player, RegionName.level_95)
    create_region(multiworld, player, RegionName.level_95_kevin)
    create_region(multiworld, player, RegionName.level_95_ries)
    create_region(multiworld, player, RegionName.level_95_tita)
    create_region(multiworld, player, RegionName.level_95_julia)
    create_region(multiworld, player, RegionName.level_95_josette)
    create_region(multiworld, player, RegionName.level_95_mueller)
    create_region(multiworld, player, RegionName.level_95_joshua)
    create_region(multiworld, player, RegionName.level_95_kloe)
    create_region(multiworld, player, RegionName.level_95_olivier)
    create_region(multiworld, player, RegionName.level_95_zin)

    create_region(multiworld, player, RegionName.level_103)
    create_region(multiworld, player, RegionName.level_103_kevin)
    create_region(multiworld, player, RegionName.level_103_ries)
    create_region(multiworld, player, RegionName.level_103_tita)
    create_region(multiworld, player, RegionName.level_103_julia)
    create_region(multiworld, player, RegionName.level_103_josette)
    create_region(multiworld, player, RegionName.level_103_mueller)
    create_region(multiworld, player, RegionName.level_103_joshua)
    create_region(multiworld, player, RegionName.level_103_kloe)
    create_region(multiworld, player, RegionName.level_103_olivier)
    create_region(multiworld, player, RegionName.level_103_zin)

    create_region(multiworld, player, RegionName.level_105)
    create_region(multiworld, player, RegionName.level_105_kevin)
    create_region(multiworld, player, RegionName.level_105_ries)
    create_region(multiworld, player, RegionName.level_105_tita)
    create_region(multiworld, player, RegionName.level_105_julia)
    create_region(multiworld, player, RegionName.level_105_josette)
    create_region(multiworld, player, RegionName.level_105_mueller)
    create_region(multiworld, player, RegionName.level_105_joshua)
    create_region(multiworld, player, RegionName.level_105_kloe)
    create_region(multiworld, player, RegionName.level_105_olivier)
    create_region(multiworld, player, RegionName.level_105_zin)

    create_region(multiworld, player, RegionName.level_111)
    create_region(multiworld, player, RegionName.level_116)
    create_region(multiworld, player, RegionName.level_124)
    create_region(multiworld, player, RegionName.level_133)
    create_region(multiworld, player, RegionName.level_136)

    create_region(multiworld, player, RegionName.jade_corridor_start)
    create_region(multiworld, player, RegionName.jade_corridor_expansion_area_1)
    create_region(multiworld, player, RegionName.jade_corridor_expansion_area_2)
    create_region(multiworld, player, RegionName.jade_corridor_arseille)
    create_region(multiworld, player, RegionName.jade_corridor_post_boss)

    create_region(multiworld, player, RegionName.day_grancel_south)
    create_region(multiworld, player, RegionName.day_grancel_north)
    create_region(multiworld, player, RegionName.day_grancel_west)
    create_region(multiworld, player, RegionName.day_grancel_east)
    create_region(multiworld, player, RegionName.day_grancel_port)
    create_region(multiworld, player, RegionName.night_grancel_south)
    create_region(multiworld, player, RegionName.night_grancel_north)
    create_region(multiworld, player, RegionName.night_grancel_west)
    create_region(multiworld, player, RegionName.night_grancel_east)
    create_region(multiworld, player, RegionName.night_grancel_port)
    create_region(multiworld, player, RegionName.grancel_bobcat)
    create_region(multiworld, player, RegionName.grancel_arena)
    create_region(multiworld, player, RegionName.grancel_arena_post_miniboss)
    create_region(multiworld, player, RegionName.grancel_castle)
    create_region(multiworld, player, RegionName.grancel_castle_basement)
    create_region(multiworld, player, RegionName.grancel_castle_basement_post_boss)

    create_region(multiworld, player, RegionName.silver_road)
    create_region(multiworld, player, RegionName.silver_road_post_boss)
    create_region(multiworld, player, RegionName.golden_road)
    create_region(multiworld, player, RegionName.golden_road_post_boss)
    create_region(multiworld, player, RegionName.regroup_area)


def connect_meta_regions(multiworld: MultiWorld, player: int):
    # fmt: off
    connect_region(
        multiworld,
        player,
        RegionName.menu,
        RegionName.hermit_garden
    )

    connect_region(
        multiworld,
        player,
        RegionName.hermit_garden,
        RegionName.lusitania
    )
    connect_region(
        multiworld,
        player,
        RegionName.lusitania,
        RegionName.hermit_garden
    )

    connect_region(
        multiworld,
        player,
        RegionName.hermit_garden,
        RegionName.jade_corridor_start
    )
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_start,
        RegionName.hermit_garden
    )

    # Assuming no progression balancing for now:
    connect_region(multiworld, player, RegionName.hermit_garden, RegionName.level_90)

    for region in chapter_1_combat_regions:
        connect_region(multiworld, player, region, RegionName.level_90)
        connect_region(multiworld, player, region, RegionName.level_95)

    for region in chapter_2_combat_regions:
        connect_region(multiworld, player, region, RegionName.level_103)
        connect_region(multiworld, player, region, RegionName.level_105)

    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_kevin, lambda state: state.has(ItemName.kevin, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_ries, lambda state: state.has(ItemName.ries, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_tita, lambda state: state.has(ItemName.tita, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_julia, lambda state: state.has(ItemName.julia, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_josette, lambda state: state.has(ItemName.josette, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_mueller, lambda state: state.has(ItemName.mueller, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_joshua, lambda state: state.has(ItemName.joshua, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_kloe, lambda state: state.has(ItemName.kloe, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_olivier, lambda state: state.has(ItemName.olivier, player))
    connect_region(multiworld, player, RegionName.level_90, RegionName.level_90_zin, lambda state: state.has(ItemName.zin, player))

    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_kevin, lambda state: state.has(ItemName.kevin, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_ries, lambda state: state.has(ItemName.ries, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_tita, lambda state: state.has(ItemName.tita, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_julia, lambda state: state.has(ItemName.julia, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_josette, lambda state: state.has(ItemName.josette, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_mueller, lambda state: state.has(ItemName.mueller, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_joshua, lambda state: state.has(ItemName.joshua, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_kloe, lambda state: state.has(ItemName.kloe, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_olivier, lambda state: state.has(ItemName.olivier, player))
    connect_region(multiworld, player, RegionName.level_95, RegionName.level_95_zin, lambda state: state.has(ItemName.zin, player))

    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_kevin, lambda state: state.has(ItemName.kevin, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_ries, lambda state: state.has(ItemName.ries, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_tita, lambda state: state.has(ItemName.tita, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_julia, lambda state: state.has(ItemName.julia, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_josette, lambda state: state.has(ItemName.josette, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_mueller, lambda state: state.has(ItemName.mueller, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_joshua, lambda state: state.has(ItemName.joshua, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_kloe, lambda state: state.has(ItemName.kloe, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_olivier, lambda state: state.has(ItemName.olivier, player))
    connect_region(multiworld, player, RegionName.level_103, RegionName.level_103_zin, lambda state: state.has(ItemName.zin, player))

    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_kevin, lambda state: state.has(ItemName.kevin, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_ries, lambda state: state.has(ItemName.ries, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_tita, lambda state: state.has(ItemName.tita, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_julia, lambda state: state.has(ItemName.julia, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_josette, lambda state: state.has(ItemName.josette, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_mueller, lambda state: state.has(ItemName.mueller, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_joshua, lambda state: state.has(ItemName.joshua, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_kloe, lambda state: state.has(ItemName.kloe, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_olivier, lambda state: state.has(ItemName.olivier, player))
    connect_region(multiworld, player, RegionName.level_105, RegionName.level_105_zin, lambda state: state.has(ItemName.zin, player))    


    # Assume the warp menu is always reachable, but add access rules to specific warps.
    connect_region(
        multiworld,
        player,
        RegionName.menu,
        RegionName.warp_menu
    )
    connect_region(
        multiworld,
        player,
        RegionName.warp_menu,
        RegionName.hermit_garden,
        lambda state: state.can_reach_region(RegionName.hermit_garden, player)
    )
    connect_region(
        multiworld,
        player,
        RegionName.warp_menu,
        RegionName.jade_corridor_start,
        lambda state: state.can_reach_region(RegionName.jade_corridor_start, player)
    )  # Jade Corridor Moon Door 1
    connect_region(  # Jade Corridor first warp + Sun Door One
        multiworld,
        player,
        RegionName.warp_menu,
        RegionName.jade_corridor_expansion_area_1,
        lambda state: state.can_reach_region(RegionName.jade_corridor_expansion_area_1, player)
    )
    connect_region(  # Jade Corridor second warp
        multiworld,
        player,
        RegionName.warp_menu,
        RegionName.jade_corridor_expansion_area_2,
        lambda state: state.can_reach_region(RegionName.jade_corridor_expansion_area_2, player)
    )
    # fmt: on


def connect_chapter1_regions(multiworld: MultiWorld, player: int):
    # fmt: off
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_start,
        RegionName.jade_corridor_expansion_area_1,
        lambda state: state.has(ItemName.jade_corridor_unlock_1, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_1,
        RegionName.jade_corridor_start,
    )

    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_1,
        RegionName.jade_corridor_expansion_area_2,
        lambda state: state.has(ItemName.jade_corridor_unlock_2, player, 1),
    )
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_2,
        RegionName.jade_corridor_expansion_area_1,
        lambda state: state.has(ItemName.jade_corridor_unlock_1, player, 1),
    )

    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_1,
        RegionName.jade_corridor_arseille,
        lambda state: state.has(ItemName.jade_corridor_arseille_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_arseille,
        RegionName.jade_corridor_expansion_area_1,
    ) 
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_2,
        RegionName.jade_corridor_post_boss,
        lambda state: state.has(ItemName.chapter_1_cleared, player)
    ) 
    # fmt: on


def connect_chapter2_regions(multiworld: MultiWorld, player: int):
    # fmt: off
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_south,
        RegionName.day_grancel_north,
        lambda state: state.has(ItemName.day_grancel_north_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_north,
        RegionName.day_grancel_south,
        lambda state: state.has(ItemName.day_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_south,
        RegionName.day_grancel_east,
        lambda state: state.has(ItemName.day_grancel_east_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_east,
        RegionName.day_grancel_south,
        lambda state: state.has(ItemName.day_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_south,
        RegionName.day_grancel_west,
        lambda state: state.has(ItemName.day_grancel_west_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_west,
        RegionName.day_grancel_south,
        lambda state: state.has(ItemName.day_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_west,
        RegionName.day_grancel_port,
        lambda state: state.has(ItemName.day_grancel_port_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_port,
        RegionName.day_grancel_west,
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_west,
        RegionName.grancel_bobcat,
        lambda state: state.has(ItemName.bobcat_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_north,
        RegionName.day_grancel_east,
        lambda state: state.has(ItemName.day_grancel_east_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_east,
        RegionName.day_grancel_north,
        lambda state: state.has(ItemName.day_grancel_north_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_north,
        RegionName.day_grancel_west,
        lambda state: state.has(ItemName.day_grancel_west_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_west,
        RegionName.day_grancel_north,
        lambda state: state.has(ItemName.day_grancel_north_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_south,
        RegionName.night_grancel_south,
        lambda state: state.has(ItemName.night_grancel_south_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_south,
        RegionName.day_grancel_south,
        lambda state: state.has(ItemName.day_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_south,
        RegionName.night_grancel_north,
        lambda state: state.has(ItemName.night_grancel_north_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_north,
        RegionName.night_grancel_south,
        lambda state: state.has(ItemName.night_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_south,
        RegionName.night_grancel_east,
        lambda state: state.has(ItemName.night_grancel_east_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_east,
        RegionName.night_grancel_south,
        lambda state: state.has(ItemName.night_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_south,
        RegionName.night_grancel_west,
        lambda state: state.has(ItemName.night_grancel_west_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_west,
        RegionName.night_grancel_south,
        lambda state: state.has(ItemName.night_grancel_south_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_west,
        RegionName.night_grancel_north,
        lambda state: state.has(ItemName.night_grancel_north_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_north,
        RegionName.night_grancel_west,
        lambda state: state.has(ItemName.night_grancel_west_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_east,
        RegionName.night_grancel_north,
        lambda state: state.has(ItemName.night_grancel_north_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_north,
        RegionName.night_grancel_east,
        lambda state: state.has(ItemName.night_grancel_east_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_west,
        RegionName.night_grancel_port,
        lambda state: state.has(ItemName.night_grancel_port_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_port,
        RegionName.night_grancel_west,
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_west,
        RegionName.grancel_bobcat,
        lambda state: state.has(ItemName.bobcat_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_east,
        RegionName.grancel_arena,
        lambda state: state.has(ItemName.grancel_arena_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.grancel_arena,
        RegionName.night_grancel_east,
    )

    connect_region(
        multiworld,
        player,
        RegionName.grancel_arena,
        RegionName.grancel_arena_post_miniboss,
        lambda state: state.has(ItemName.grancel_arena_boss_cleared, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_north,
        RegionName.grancel_castle,
        lambda state: state.has(ItemName.grancel_castle_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle,
        RegionName.night_grancel_north,
        lambda state: state.has(ItemName.night_grancel_north_unlock, player, 1)
    )

    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle,
        RegionName.grancel_castle_basement,
        lambda state: state.has(ItemName.grancel_castle_basement_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle_basement,
        RegionName.grancel_castle,
        lambda state: state.has(ItemName.grancel_castle_unlock, player, 1)
    )
    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle_basement,
        RegionName.grancel_castle_basement_post_boss,
        lambda state: state.has(ItemName.chapter_2_cleared, player, 1)
    )    
    # fmt: on


def connect_chapter3_regions(multiworld: MultiWorld, player: int, optional_boss_fights: bool):
    # fmt: off
    connect_region(
        multiworld,
        player,
        RegionName.golden_road,
        RegionName.regroup_area,
        lambda state: state.has(ItemName.regroup_area_unlock, player) and state.has(ItemName.chapter_3_golden_road_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.regroup_area,
        RegionName.golden_road,
        lambda state: state.has(ItemName.golden_road_unlock, player) and state.has(ItemName.chapter_3_golden_road_cleared, player) if not optional_boss_fights else True
    )

    connect_region(
        multiworld,
        player,
        RegionName.silver_road,
        RegionName.regroup_area,
        lambda state: state.has(ItemName.regroup_area_unlock, player) and state.has(ItemName.chapter_3_silver_road_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.regroup_area,
        RegionName.silver_road,
        lambda state: state.has(ItemName.silver_road_unlock, player) and state.has(ItemName.chapter_3_silver_road_cleared, player) if not optional_boss_fights else True
    )

    connect_region(
        multiworld,
        player,
        RegionName.silver_road,
        RegionName.silver_road_post_boss,
        lambda state: state.has(ItemName.chapter_3_silver_road_cleared, player)
    )
    connect_region(
        multiworld,
        player,
        RegionName.golden_road,
        RegionName.golden_road_post_boss,
        lambda state: state.has(ItemName.chapter_3_golden_road_cleared, player)
    )      
    # fmt: on


def connect_regions(multiworld: MultiWorld, player: int, optional_boss_fights: bool):
    """Connect AP regions for Trails in the Sky the 3rd"""
    # fmt: off
    connect_meta_regions(multiworld, player)
    connect_chapter1_regions(multiworld, player)
    connect_chapter2_regions(multiworld, player)
    connect_chapter3_regions(multiworld, player, optional_boss_fights)

    # TODO: Rework these once out of order region is a thing
    # Jade Corridor to Day Grancel
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_2,
        RegionName.day_grancel_south,
        lambda state: state.has(ItemName.day_grancel_south_unlock, player) and state.has(ItemName.chapter_1_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.day_grancel_south,
        RegionName.jade_corridor_expansion_area_2,
        lambda state: state.has(ItemName.jade_corridor_unlock_2, player, 1)
    )

    # Jade Corridor to Night Grancel
    connect_region(
        multiworld,
        player,
        RegionName.jade_corridor_expansion_area_2,
        RegionName.night_grancel_south,
        lambda state: state.has(ItemName.night_grancel_south_unlock, player) and state.has(ItemName.chapter_1_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.night_grancel_south,
        RegionName.jade_corridor_expansion_area_2,
        lambda state: state.has(ItemName.jade_corridor_unlock_2, player, 1)
    )

    # Grancel Castle Basement to Silver Road
    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle_basement,
        RegionName.silver_road,
        lambda state: state.has(ItemName.silver_road_unlock, player) and state.has(ItemName.chapter_2_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.silver_road,
        RegionName.grancel_castle_basement,
    )

    # Grancel Castle Basement to Golden Road
    connect_region(
        multiworld,
        player,
        RegionName.grancel_castle_basement,
        RegionName.golden_road,
        lambda state: state.has(ItemName.golden_road_unlock, player) and state.has(ItemName.chapter_2_cleared, player) if not optional_boss_fights else True
    )
    connect_region(
        multiworld,
        player,
        RegionName.golden_road,
        RegionName.grancel_castle_basement,
    )
