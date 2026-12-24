from collections import Counter, namedtuple
import re
from typing import Dict

from ..names.item_name import ItemName
from ..names.location_name import LocationName
from ..names.region_name import RegionName
from ..names.check_type_name import CheckTypeName
from ..tables.craft_list import craft_name_to_id

LocationData = namedtuple('LocationData', ['flag', 'check_type', 'region', 'vanilla_item'])


# fmt: off
#   Location                                                                           Flag                     Check type                      Region                                        Vanilla item

location_table = dict([

    ## Character Initial Gear
    ### Kevin
    (LocationName.kevin_initial_weapon,                                                     LocationData(1180,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    (LocationName.kevin_initial_armor,                                                      LocationData(1181,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    (LocationName.kevin_initial_boots,                                                      LocationData(1182,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    ### Ries
    (LocationName.ries_initial_weapon,                                                      LocationData(1240,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    (LocationName.ries_initial_armor,                                                       LocationData(1241,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    (LocationName.ries_initial_boots,                                                       LocationData(1242,     CheckTypeName.character_gear,     RegionName.hermit_garden,                       "")),
    ### Tita
    (LocationName.tita_initial_weapon,                                                      LocationData(1160,     CheckTypeName.character_gear,     RegionName.jade_corridor_start,                 "")),
    (LocationName.tita_initial_armor,                                                       LocationData(1161,     CheckTypeName.character_gear,     RegionName.jade_corridor_start,                 "")),
    (LocationName.tita_initial_boots,                                                       LocationData(1162,     CheckTypeName.character_gear,     RegionName.jade_corridor_start,                 "")),
    (LocationName.tita_orbment_item_1,                                                      LocationData(1163,     CheckTypeName.character_quartz,   RegionName.jade_corridor_start,                 ItemName.ep_cut_2)),
    (LocationName.tita_orbment_item_2,                                                      LocationData(1164,     CheckTypeName.character_quartz,   RegionName.jade_corridor_start,                 ItemName.attack_1)),
    (LocationName.tita_orbment_item_3,                                                      LocationData(1165,     CheckTypeName.character_quartz,   RegionName.jade_corridor_start,                 ItemName.eagle_eye)),
    (LocationName.tita_orbment_item_4,                                                      LocationData(1166,     CheckTypeName.character_quartz,   RegionName.jade_corridor_start,                 ItemName.hp_1)),
    ### Julia
    (LocationName.julia_initial_weapon,                                                     LocationData(1230,     CheckTypeName.character_gear,     RegionName.jade_corridor_arseille,              "")),
    (LocationName.julia_initial_armor,                                                      LocationData(1231,     CheckTypeName.character_gear,     RegionName.jade_corridor_arseille,              "")),
    (LocationName.julia_initial_boots,                                                      LocationData(1232,     CheckTypeName.character_gear,     RegionName.jade_corridor_arseille,              "")),
    (LocationName.julia_orbment_item_1,                                                     LocationData(1233,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.ep_cut_2)),
    (LocationName.julia_orbment_item_2,                                                     LocationData(1234,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.action_1)),
    (LocationName.julia_orbment_item_3,                                                     LocationData(1235,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.hit_1)),
    (LocationName.julia_orbment_item_4,                                                     LocationData(1236,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.range_1)),
    (LocationName.julia_orbment_item_5,                                                     LocationData(1237,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.move_1)),
    (LocationName.julia_orbment_item_6,                                                     LocationData(1238,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.attack_1)),
    (LocationName.julia_orbment_item_7,                                                     LocationData(1239,     CheckTypeName.character_quartz,   RegionName.jade_corridor_arseille,              ItemName.shield_1)),
    ### Mueller
    (LocationName.mueller_initial_weapon,                                                   LocationData(1220,     CheckTypeName.character_gear,     RegionName.day_grancel_east,                    "")),
    (LocationName.mueller_initial_armor,                                                    LocationData(1221,     CheckTypeName.character_gear,     RegionName.day_grancel_east,                    "")),
    (LocationName.mueller_initial_boots,                                                    LocationData(1222,     CheckTypeName.character_gear,     RegionName.day_grancel_east,                    "")),
    (LocationName.mueller_orbment_item_1,                                                   LocationData(1223,     CheckTypeName.character_quartz,   RegionName.day_grancel_east,                    ItemName.hp_2)),
    (LocationName.mueller_orbment_item_2,                                                   LocationData(1224,     CheckTypeName.character_quartz,   RegionName.day_grancel_east,                    ItemName.action_2)),
    (LocationName.mueller_orbment_item_3,                                                   LocationData(1225,     CheckTypeName.character_quartz,   RegionName.day_grancel_east,                    ItemName.hit_1)),
    (LocationName.mueller_orbment_item_4,                                                   LocationData(1226,     CheckTypeName.character_quartz,   RegionName.day_grancel_east,                    ItemName.attack_2)),
    (LocationName.mueller_orbment_item_5,                                                   LocationData(1227,     CheckTypeName.character_quartz,   RegionName.day_grancel_east,                    ItemName.move_1)),
    ### Josette
    (LocationName.josette_initial_weapon,                                                   LocationData(1200,     CheckTypeName.character_gear,     RegionName.grancel_bobcat,                      "")),
    (LocationName.josette_initial_armor,                                                    LocationData(1201,     CheckTypeName.character_gear,     RegionName.grancel_bobcat,                      "")),
    (LocationName.josette_initial_boots,                                                    LocationData(1202,     CheckTypeName.character_gear,     RegionName.grancel_bobcat,                      "")),
    (LocationName.josette_orbment_item_1,                                                   LocationData(1203,     CheckTypeName.character_quartz,   RegionName.grancel_bobcat,                      ItemName.defense_2)),
    (LocationName.josette_orbment_item_2,                                                   LocationData(1204,     CheckTypeName.character_quartz,   RegionName.grancel_bobcat,                      ItemName.ep_cut_2)),
    (LocationName.josette_orbment_item_3,                                                   LocationData(1205,     CheckTypeName.character_quartz,   RegionName.grancel_bobcat,                      ItemName.poison)),
    (LocationName.josette_orbment_item_4,                                                   LocationData(1206,     CheckTypeName.character_quartz,   RegionName.grancel_bobcat,                      ItemName.attack_2)),
    ### Joshua
    (LocationName.joshua_initial_weapon,                                                    LocationData(1110,     CheckTypeName.character_gear,     RegionName.grancel_arena_post_miniboss,         "")),
    (LocationName.joshua_initial_armor,                                                     LocationData(1111,     CheckTypeName.character_gear,     RegionName.grancel_arena_post_miniboss,         "")),
    (LocationName.joshua_initial_boots,                                                     LocationData(1112,     CheckTypeName.character_gear,     RegionName.grancel_arena_post_miniboss,         "")),
    (LocationName.joshua_orbment_item_1,                                                    LocationData(1113,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.action_2)),
    (LocationName.joshua_orbment_item_2,                                                    LocationData(1114,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.evade_2)),
    (LocationName.joshua_orbment_item_3,                                                    LocationData(1115,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.ep_cut_1)),
    (LocationName.joshua_orbment_item_4,                                                    LocationData(1116,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.cast_1)),
    (LocationName.joshua_orbment_item_5,                                                    LocationData(1117,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.ep_2)),
    (LocationName.joshua_orbment_item_6,                                                    LocationData(1118,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.mind_2)),
    (LocationName.joshua_orbment_item_7,                                                    LocationData(1119,     CheckTypeName.character_quartz,   RegionName.grancel_arena_post_miniboss,         ItemName.attack_2)),
    ### Kloe
    (LocationName.kloe_initial_weapon,                                                      LocationData(1410,     CheckTypeName.character_gear,     RegionName.grancel_castle_basement_post_boss,   "")),
    (LocationName.kloe_initial_armor,                                                       LocationData(1411,     CheckTypeName.character_gear,     RegionName.grancel_castle_basement_post_boss,   "")),
    (LocationName.kloe_initial_boots,                                                       LocationData(1412,     CheckTypeName.character_gear,     RegionName.grancel_castle_basement_post_boss,   "")),
    (LocationName.kloe_orbment_item_1,                                                      LocationData(1413,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.hp_2)),
    (LocationName.kloe_orbment_item_2,                                                      LocationData(1414,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.mind_2)),
    (LocationName.kloe_orbment_item_3,                                                      LocationData(1415,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.ep_2)),
    (LocationName.kloe_orbment_item_4,                                                      LocationData(1416,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.heal)),
    (LocationName.kloe_orbment_item_5,                                                      LocationData(1417,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.ep_cut_2)),
    (LocationName.kloe_orbment_item_6,                                                      LocationData(1418,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.shield_2)),
    (LocationName.kloe_orbment_item_7,                                                      LocationData(1419,     CheckTypeName.character_quartz,   RegionName.grancel_castle_basement_post_boss,   ItemName.cast_1)),
    ### Olivier
    (LocationName.olivier_initial_weapon,                                                   LocationData(1310,     CheckTypeName.character_gear,     RegionName.golden_road_post_boss,               "")),
    (LocationName.olivier_initial_armor,                                                    LocationData(1311,     CheckTypeName.character_gear,     RegionName.golden_road_post_boss,               "")),
    (LocationName.olivier_initial_boots,                                                    LocationData(1312,     CheckTypeName.character_gear,     RegionName.golden_road_post_boss,               "")),
    (LocationName.olivier_orbment_item_1,                                                   LocationData(1313,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.ep_3)),
    (LocationName.olivier_orbment_item_2,                                                   LocationData(1314,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.hit_3)),
    (LocationName.olivier_orbment_item_3,                                                   LocationData(1315,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.defense_2)),
    (LocationName.olivier_orbment_item_4,                                                   LocationData(1316,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.attack_2)),
    (LocationName.olivier_orbment_item_5,                                                   LocationData(1317,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.evade_2)),
    (LocationName.olivier_orbment_item_6,                                                   LocationData(1318,     CheckTypeName.character_quartz,   RegionName.golden_road_post_boss,               ItemName.move_2)),
    ### Zin
    (LocationName.zin_initial_weapon,                                                       LocationData(1710,     CheckTypeName.character_gear,     RegionName.silver_road_post_boss,               "")),
    (LocationName.zin_initial_armor,                                                        LocationData(1711,     CheckTypeName.character_gear,     RegionName.silver_road_post_boss,               "")),
    (LocationName.zin_initial_boots,                                                        LocationData(1712,     CheckTypeName.character_gear,     RegionName.silver_road_post_boss,               "")),
    (LocationName.zin_orbment_item_1,                                                       LocationData(1713,     CheckTypeName.character_quartz,   RegionName.silver_road_post_boss,               ItemName.defense_3)),
    (LocationName.zin_orbment_item_2,                                                       LocationData(1714,     CheckTypeName.character_quartz,   RegionName.silver_road_post_boss,               ItemName.hp_3)),
    (LocationName.zin_orbment_item_3,                                                       LocationData(1715,     CheckTypeName.character_quartz,   RegionName.silver_road_post_boss,               ItemName.ep_cut_2)),
    (LocationName.zin_orbment_item_4,                                                       LocationData(1716,     CheckTypeName.character_quartz,   RegionName.silver_road_post_boss,               ItemName.mute)),
    (LocationName.zin_orbment_item_5,                                                       LocationData(1717,     CheckTypeName.character_quartz,   RegionName.silver_road_post_boss,               ItemName.move_3)),

    ## Sealing Stones
    ### Tita
    (LocationName.sealing_stone_tita,                                                       LocationData(906,      CheckTypeName.character,          RegionName.jade_corridor_start,                 ItemName.tita)),
    (LocationName.sealing_stone_jade_corridor_1_unlock,                                     LocationData(2256,     CheckTypeName.area_unlock,        RegionName.jade_corridor_start,                 ItemName.jade_corridor_unlock_1)),
    (LocationName.sealing_stone_arseille_unlock,                                            LocationData(2258,     CheckTypeName.area_unlock,        RegionName.jade_corridor_start,                 ItemName.jade_corridor_arseille_unlock)),
    ### Julia
    (LocationName.sealing_stone_julia,                                                      LocationData(913,      CheckTypeName.character,          RegionName.jade_corridor_arseille,              ItemName.julia)),
    (LocationName.sealing_stone_jade_corridor_2_unlock,                                     LocationData(2257,     CheckTypeName.area_unlock,        RegionName.jade_corridor_arseille,              ItemName.jade_corridor_unlock_2)),
    ### Mueller
    (LocationName.sealing_stone_mueller,                                                    LocationData(912,      CheckTypeName.character,          RegionName.day_grancel_east,                    ItemName.mueller)),
    (LocationName.sealing_stone_day_grancel_west_unlock,                                    LocationData(2262,     CheckTypeName.area_unlock,        RegionName.day_grancel_east,                    ItemName.day_grancel_west_unlock)),
    (LocationName.sealing_stone_day_grancel_port_unlock,                                    LocationData(2270,     CheckTypeName.area_unlock,        RegionName.day_grancel_east,                    ItemName.day_grancel_port_unlock)),
    ### Josette
    (LocationName.sealing_stone_josette,                                                    LocationData(910,      CheckTypeName.character,          RegionName.grancel_bobcat,                      ItemName.josette)),
    (LocationName.sealing_stone_night_grancel_south_unlock,                                 LocationData(2263,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.night_grancel_south_unlock)),
    (LocationName.sealing_stone_night_grancel_north_unlock,                                 LocationData(2264,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.night_grancel_north_unlock)),
    (LocationName.sealing_stone_night_grancel_east_unlock,                                  LocationData(2265,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.night_grancel_east_unlock)),
    (LocationName.sealing_stone_night_grancel_west_unlock,                                  LocationData(2266,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.night_grancel_west_unlock)),
    (LocationName.sealing_stone_night_grancel_port_unlock,                                  LocationData(2271,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.night_grancel_port_unlock)),
    (LocationName.sealing_stone_grancel_arena_unlock,                                       LocationData(2269,     CheckTypeName.area_unlock,        RegionName.grancel_bobcat,                      ItemName.grancel_arena_unlock)),
    ### Joshua
    (LocationName.sealing_stone_joshua,                                                     LocationData(901,      CheckTypeName.character,          RegionName.grancel_arena_post_miniboss,         ItemName.joshua)),
    (LocationName.sealing_stone_grancel_castle_unlock,                                      LocationData(2268,     CheckTypeName.area_unlock,        RegionName.grancel_arena_post_miniboss,         ItemName.grancel_castle_unlock)),

    ### Kloe
    (LocationName.sealing_stone_kloe,                                                       LocationData(904,      CheckTypeName.character,          RegionName.grancel_castle_basement_post_boss,   ItemName.kloe)),
    (LocationName.sealing_stone_golden_road_unlock,                                         LocationData(2275,     CheckTypeName.area_unlock,        RegionName.grancel_castle_basement_post_boss,   ItemName.golden_road_unlock)),
    (LocationName.sealing_stone_silver_road_unlock,                                         LocationData(2276,     CheckTypeName.area_unlock,        RegionName.grancel_castle_basement_post_boss,   ItemName.silver_road_unlock)),
    (LocationName.sealing_stone_regroup_area_unlock,                                        LocationData(2277,     CheckTypeName.area_unlock,        RegionName.grancel_castle_basement_post_boss,   ItemName.regroup_area_unlock)),

    ### Olivier
    (LocationName.sealing_stone_olivier,                                                    LocationData(903,      CheckTypeName.character,          RegionName.golden_road_post_boss,               ItemName.olivier)),

    ### Zin
    (LocationName.sealing_stone_zin,                                                        LocationData(907,      CheckTypeName.character,          RegionName.silver_road_post_boss,               ItemName.zin)),

    ## Bosses / Generic Location
    (LocationName.chapter1_boss_defeated,                                                   LocationData(9757,     CheckTypeName.boss,               RegionName.jade_corridor_expansion_area_2,      ItemName.chapter_1_cleared)),
    (LocationName.chapter1_boss_day_grancel_south_unlock,                                   LocationData(2259,     CheckTypeName.area_unlock,        RegionName.jade_corridor_post_boss,             ItemName.day_grancel_south_unlock)),
    (LocationName.chapter1_boss_day_grancel_north_unlock,                                   LocationData(2260,     CheckTypeName.area_unlock,        RegionName.jade_corridor_post_boss,             ItemName.day_grancel_north_unlock)),
    (LocationName.miniboss_day_grancel_east_unlock,                                         LocationData(2261,     CheckTypeName.area_unlock,        RegionName.day_grancel_north,                   ItemName.day_grancel_east_unlock)),
    (LocationName.miniboss_grancel_arena,                                                   LocationData(10600,    CheckTypeName.boss,               RegionName.grancel_arena,                       ItemName.grancel_arena_boss_cleared)),
    (LocationName.miniboss_bobcat_unlock,                                                   LocationData(2267,     CheckTypeName.area_unlock,        RegionName.day_grancel_port,                    ItemName.bobcat_unlock)),
    (LocationName.chapter2_grancel_basement_unlock,                                         LocationData(2273,     CheckTypeName.area_unlock,        RegionName.grancel_castle,                      ItemName.grancel_castle_basement_unlock)),
    (LocationName.chapter2_boss_defeated,                                                   LocationData(274,      CheckTypeName.boss,               RegionName.grancel_castle_basement,             ItemName.chapter_2_cleared)),
    (LocationName.chapter3_golden_road_boss_defeated,                                       LocationData(10247,    CheckTypeName.boss,               RegionName.golden_road,                         ItemName.chapter_3_golden_road_cleared)),
    (LocationName.chapter3_silver_road_boss_defeated,                                       LocationData(10250,    CheckTypeName.boss,               RegionName.silver_road,                         ItemName.chapter_3_silver_road_cleared)),
    (LocationName.chapter3_cleared,                                                         LocationData(10251,    CheckTypeName.boss,               RegionName.regroup_area,                        ItemName.chapter_3_cleared)),

    ## Chests
    ### Lusitania
    (LocationName.lusitania_chest_bedroom_beside_banquet,                                   LocationData(9720,     CheckTypeName.chest,              RegionName.lusitania,                           ItemName.teara_balm)),
    (LocationName.lusitania_chest_bedroom_past_library,                                     LocationData(9721,     CheckTypeName.chest,              RegionName.lusitania,                           ItemName.ep_charge)),
    (LocationName.lusitania_chest_bedroom_past_casino_left,                                 LocationData(9722,     CheckTypeName.chest,              RegionName.lusitania,                           ItemName.teara_balm)),
    (LocationName.lusitania_chest_bedroom_past_casino_right,                                LocationData(9723,     CheckTypeName.chest,              RegionName.lusitania,                           ItemName.ep_charge)),
    ### Jade Corridor
    #### Start
    (LocationName.jade_corridor_chest_first_hall_straight_from_start,                       LocationData(9857,     CheckTypeName.chest,              RegionName.jade_corridor_start,                 ItemName.information)),
    (LocationName.jade_corridor_chest_first_hall_elevated_platform,                         LocationData(9858,     CheckTypeName.chest,              RegionName.jade_corridor_start,                 ItemName.tear_balm)),
    (LocationName.jade_corridor_chest_first_hall_before_first_warp,                         LocationData(9859,     CheckTypeName.chest,              RegionName.jade_corridor_start,                 ItemName.mira_300)),
    #### Area 1
    (LocationName.jade_corridor_chest_down_from_checkpoint_lowered_platform_second_chest,   LocationData(9864,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_1,      ItemName.extra_spicy_fries)),
    (LocationName.jade_corridor_chest_down_from_checkpoint_lowered_platform_third_chest,    LocationData(9865,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_1,      ItemName.tear_balm)),
    (LocationName.jade_corridor_chest_down_from_checkpoint_lowered_platform_first_chest,    LocationData(9866,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_1,      ItemName.smelling_salts)),
    (LocationName.jade_corridor_chest_left_of_sun_door_one,                                 LocationData(9867,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_1,      ItemName.black_bangle)),
    (LocationName.jade_corridor_chest_right_of_sun_door_one,                                LocationData(9868,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_1,      ItemName.glam_choker)),
    #### Arseille
    (LocationName.jade_corridor_chest_arseille_deck,                                        LocationData(9869,     CheckTypeName.chest,              RegionName.jade_corridor_arseille,              ItemName.royal_spikes)),
    (LocationName.jade_corridor_chest_arseille_confrence_room,                              LocationData(9872,     CheckTypeName.chest,              RegionName.jade_corridor_arseille,              ItemName.hit_2)),
    (LocationName.jade_corridor_chest_arseille_kitchen,                                     LocationData(9873,     CheckTypeName.chest,              RegionName.jade_corridor_arseille,              ItemName.easy_paella_recipe)),
    (LocationName.jade_corridor_chest_arseille_bedroom_one,                                 LocationData(9874,     CheckTypeName.chest,              RegionName.jade_corridor_arseille,              ItemName.reviving_balm)),
    (LocationName.jade_corridor_chest_arseille_bedroom_two,                                 LocationData(9875,     CheckTypeName.chest,              RegionName.jade_corridor_arseille,              ItemName.mira_300)),
    #### Area 2
    (LocationName.jade_corridor_chest_left_from_checkpoint_first_chest,                     LocationData(9880,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_2,      ItemName.fresh_water)),
    (LocationName.jade_corridor_chest_left_from_checkpoint_second_chest,                    LocationData(9881,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_2,      ItemName.lower_elements_sepith_50)),
    (LocationName.jade_corridor_chest_left_from_checkpoint_third_chest,                     LocationData(9884,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_2,      ItemName.fishy_finale)),
    (LocationName.jade_corridor_chest_left_from_checkpoint_fourth_chest,                    LocationData(9885,     CheckTypeName.chest,              RegionName.jade_corridor_expansion_area_2,      ItemName.higher_elements_sepith_50)),

    ### Grancel
    #### Day
    ##### South
    (LocationName.day_grancel_south_house_behind_arms_dealer,                               LocationData(10112,    CheckTypeName.chest,              RegionName.day_grancel_south,                   ItemName.insulating_tape)),
    (LocationName.day_grancel_south_bar,                                                    LocationData(10113,    CheckTypeName.chest,              RegionName.day_grancel_south,                   ItemName.smelling_salts)),
    (LocationName.day_grancel_south_arms_dealer,                                            LocationData(10116,    CheckTypeName.chest,              RegionName.day_grancel_south,                   ItemName.akashic_heart)),
    (LocationName.day_grancel_south_orbment_store,                                          LocationData(10119,    CheckTypeName.chest,              RegionName.day_grancel_south,                   ItemName.hp_2)),
    (LocationName.day_grancel_south_house_behind_bracer_guild,                              LocationData(10120,    CheckTypeName.chest,              RegionName.day_grancel_south,                   ItemName.fried_phoenix)),
    ##### West
    (LocationName.day_grancel_west_house_east_of_stairs,                                    LocationData(10114,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.s_tablet)),
    (LocationName.day_grancel_west_house_west_of_stairs,                                    LocationData(10115,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.teara_balm)),
    (LocationName.day_grancel_west_restaurant_left_chest,                                   LocationData(10121,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.brain_roast)),
    (LocationName.day_grancel_west_restaurant_right_chest,                                  LocationData(10122,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.swingwich)),
    (LocationName.day_grancel_west_church_behind_the_lectern,                               LocationData(10123,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.celestial_balm)),
    (LocationName.day_grancel_west_church_se_room,                                          LocationData(10124,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.teara_balm)),
    (LocationName.day_grancel_west_church_sw_room,                                          LocationData(10125,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.stun_gb)),
    (LocationName.day_grancel_west_liberl_news,                                             LocationData(10133,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.black_bangle_plus)),
    (LocationName.day_grancel_west_north_house,                                             LocationData(10173,    CheckTypeName.chest,              RegionName.day_grancel_west,                    ItemName.lower_elements_sepith_50)),
    ##### North
    (LocationName.day_grancel_north_hotel_2nd_floor_lobby,                                  LocationData(10126,    CheckTypeName.chest,              RegionName.day_grancel_north,                   ItemName.white_bracelet)),
    (LocationName.day_grancel_north_hotel_1st_floor_ne_room,                                LocationData(10127,    CheckTypeName.chest,              RegionName.day_grancel_north,                   ItemName.mira_500)),
    (LocationName.day_grancel_north_hotel_2nd_floor_se_room,                                LocationData(10128,    CheckTypeName.chest,              RegionName.day_grancel_north,                   ItemName.mira_500)),
    (LocationName.day_grancel_north_hotel_2nd_floor_nw_room,                                LocationData(10129,    CheckTypeName.chest,              RegionName.day_grancel_north,                   ItemName.mira_500)),
    (LocationName.day_grancel_north_west_house,                                             LocationData(10172,    CheckTypeName.chest,              RegionName.day_grancel_north,                   ItemName.lower_elements_sepith_50)),
    ##### East
    (LocationName.day_grancel_east_erebonian_embassy_center_room,                           LocationData(10174,    CheckTypeName.chest,              RegionName.day_grancel_east,                    ItemName.bestia_coat)),
    (LocationName.day_grancel_east_erebonian_embassy_right_room,                            LocationData(10175,    CheckTypeName.chest,              RegionName.day_grancel_east,                    ItemName.teara_balm)),
    (LocationName.day_grancel_east_department_store_se,                                     LocationData(10176,    CheckTypeName.chest,              RegionName.day_grancel_east,                    ItemName.proxy_puppet)),
    (LocationName.day_grancel_east_department_store_ne,                                     LocationData(10177,    CheckTypeName.chest,              RegionName.day_grancel_east,                    ItemName.softening_balm)),
    (LocationName.day_grancel_east_department_store_nw,                                     LocationData(10178,    CheckTypeName.chest,              RegionName.day_grancel_east,                    ItemName.septium_drops)),
    ##### Port
    (LocationName.day_grancel_port_east_of_boat,                                            LocationData(10160,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.teara_balm)),
    (LocationName.day_grancel_port_west_of_boat,                                            LocationData(10161,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.purging_balm)),
    (LocationName.day_grancel_port_around_2nd_warehouse,                                    LocationData(10162,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.purging_balm)),
    (LocationName.day_grancel_port_before_2nd_warehouse,                                    LocationData(10163,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.crimson_eye)),
    (LocationName.day_grancel_port_west_after_first_warehouse,                              LocationData(10164,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.teara_balm)),
    (LocationName.day_grancel_port_near_lighthouse,                                         LocationData(10165,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.scent)),
    (LocationName.day_grancel_port_south_east_of_boat,                                      LocationData(10166,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.ep_charge)),
    (LocationName.day_grancel_port_first_warehouse,                                         LocationData(10168,    CheckTypeName.chest,              RegionName.day_grancel_port,                    ItemName.long_barrel_2)),
    #### Night
    ##### South
    (LocationName.night_grancel_south_house_behind_arms_dealer,                             LocationData(7112,     CheckTypeName.chest,              RegionName.night_grancel_south,                 "")),
    (LocationName.night_grancel_south_bar,                                                  LocationData(7113,     CheckTypeName.chest,              RegionName.night_grancel_south,                 "")),
    (LocationName.night_grancel_south_arms_dealer,                                          LocationData(7116,     CheckTypeName.chest,              RegionName.night_grancel_south,                 "")),
    (LocationName.night_grancel_south_orbment_store,                                        LocationData(7119,     CheckTypeName.chest,              RegionName.night_grancel_south,                 "")),
    (LocationName.night_grancel_south_house_behind_bracer_guild,                            LocationData(7120,     CheckTypeName.chest,              RegionName.night_grancel_south,                 "")),
    ##### West
    (LocationName.night_grancel_west_house_east_of_stairs,                                  LocationData(7114,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_house_west_of_stairs,                                  LocationData(7115,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_restaurant_left_chest,                                 LocationData(7121,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_restaurant_right_chest,                                LocationData(7122,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_church_behind_the_lectern,                             LocationData(7123,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_church_se_room,                                        LocationData(7124,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_church_sw_room,                                        LocationData(7125,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_liberl_news,                                           LocationData(7133,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    (LocationName.night_grancel_west_north_house,                                           LocationData(7173,     CheckTypeName.chest,              RegionName.night_grancel_west,                  "")),
    ##### North
    (LocationName.night_grancel_north_hotel_2nd_floor_lobby,                                LocationData(7126,     CheckTypeName.chest,              RegionName.night_grancel_north,                 "")),
    (LocationName.night_grancel_north_hotel_1st_floor_ne_room,                              LocationData(7127,     CheckTypeName.chest,              RegionName.night_grancel_north,                 "")),
    (LocationName.night_grancel_north_hotel_2nd_floor_se_room,                              LocationData(7128,     CheckTypeName.chest,              RegionName.night_grancel_north,                 "")),
    (LocationName.night_grancel_north_hotel_2nd_floor_nw_room,                              LocationData(7129,     CheckTypeName.chest,              RegionName.night_grancel_north,                 "")),
    (LocationName.night_grancel_north_west_house,                                           LocationData(7172,     CheckTypeName.chest,              RegionName.night_grancel_north,                 "")),
    ##### East
    (LocationName.night_grancel_east_erebonian_embassy_center_room,                         LocationData(7174,     CheckTypeName.chest,              RegionName.night_grancel_east,                  "")),
    (LocationName.night_grancel_east_erebonian_embassy_right_room,                          LocationData(7175,     CheckTypeName.chest,              RegionName.night_grancel_east,                  "")),
    (LocationName.night_grancel_east_department_store_se,                                   LocationData(7176,     CheckTypeName.chest,              RegionName.night_grancel_east,                  "")),
    (LocationName.night_grancel_east_department_store_ne,                                   LocationData(7177,     CheckTypeName.chest,              RegionName.night_grancel_east,                  "")),
    (LocationName.night_grancel_east_department_store_nw,                                   LocationData(7178,     CheckTypeName.chest,              RegionName.night_grancel_east,                  "")),
    ##### Port
    (LocationName.night_grancel_port_east_of_boat,                                          LocationData(7160,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_west_of_boat,                                          LocationData(7161,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_around_2nd_warehouse,                                  LocationData(7162,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_before_2nd_warehouse,                                  LocationData(7163,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_west_after_first_warehouse,                            LocationData(7164,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_near_lighthouse,                                       LocationData(7165,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_south_east_of_boat,                                    LocationData(7166,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    (LocationName.night_grancel_port_first_warehouse,                                       LocationData(7168,     CheckTypeName.chest,              RegionName.night_grancel_port,                  "")),
    #### Castle
    (LocationName.grancel_castle_balcony_west_chest,                                        LocationData(10136,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.teara_balm)),
    (LocationName.grancel_castle_balcony_south_chest,                                       LocationData(10137,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.attack_2)),
    (LocationName.grancel_castle_dining_room,                                               LocationData(10138,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.shield_2)),
    (LocationName.grancel_castle_west_room,                                                 LocationData(10144,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.teara_balm)),
    (LocationName.grancel_castle_kitchen_left,                                              LocationData(10145,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.queenly_cookie)),
    (LocationName.grancel_castle_kitchen_right,                                             LocationData(10146,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.fluffy_crepe)),
    (LocationName.grancel_castle_throne_room,                                               LocationData(10147,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.glam_choker_plus)),
    (LocationName.grancel_castle_2nd_floor_east_corridor_sw_room,                           LocationData(10148,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.zeram_powder)),
    (LocationName.grancel_castle_2nd_floor_westmost_room,                                   LocationData(10149,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.pearl_earring)),
    (LocationName.grancel_castle_basement_north,                                            LocationData(10150,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.repellent_dish)),
    (LocationName.grancel_castle_basement_south,                                            LocationData(10151,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.teara_balm)),
    (LocationName.grancel_castle_queens_bedroom,                                            LocationData(10152,    CheckTypeName.chest,              RegionName.grancel_castle,                      ItemName.haze)),

    ### Silver Road
    (LocationName.silver_road_1_left_of_entrance,                                           LocationData(10384,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.tearal_balm)),
    (LocationName.silver_road_1_before_triple,                                              LocationData(10391,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.gaia_greaves)),
    (LocationName.silver_road_1_triple_left,                                                LocationData(10389,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.miso_fish)),
    (LocationName.silver_road_1_triple_center,                                              LocationData(10385,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.hp_3)),
    (LocationName.silver_road_1_triple_right,                                               LocationData(10390,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.castel_castella)),
    (LocationName.silver_road_1_first_chest_along_path,                                     LocationData(10387,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.reviving_balm)),
    (LocationName.silver_road_1_second_chest_along_path,                                    LocationData(10388,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.tiger_heart)),
    (LocationName.silver_road_1_before_teleporter,                                          LocationData(10386,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.pearl_earring_plus)),
    (LocationName.silver_road_1_behind_teleporter,                                          LocationData(10411,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.skull_pendant)),
    (LocationName.silver_road_2_first_chest,                                                LocationData(10392,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.all_sepith_100_50)),
    (LocationName.silver_road_2_second_chest,                                               LocationData(10412,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.attack_3)),
    (LocationName.silver_road_2_third_chest,                                                LocationData(10369,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.silvahn)),
    (LocationName.silver_road_2_fourth_chest,                                               LocationData(10394,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.kumo_no_tachi)),
    (LocationName.silver_road_2_fifth_chest,                                                LocationData(10393,    CheckTypeName.chest,              RegionName.silver_road,                         ItemName.reviving_balm)),
    ### Golden Road
    (LocationName.golden_road_1_right_of_entrance,                                          LocationData(10400,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.tearal_balm)),
    (LocationName.golden_road_1_left_at_second_intersection,                                LocationData(10402,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.stinger_m)),
    (LocationName.golden_road_1_first_triple_center,                                        LocationData(10401,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.sting_edges)),
    (LocationName.golden_road_1_first_triple_left,                                          LocationData(10404,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.amar_spiritus)),
    (LocationName.golden_road_1_first_triple_right,                                         LocationData(10405,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.all_sepith_100)),
    (LocationName.golden_road_1_second_triple_center,                                       LocationData(10403,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.silver_earring)),
    (LocationName.golden_road_1_second_triple_right,                                        LocationData(10406,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.mira_1000)),
    (LocationName.golden_road_1_second_triple_left,                                         LocationData(10407,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.all_sepith_100)),
    (LocationName.golden_road_1_behind_teleporter,                                          LocationData(10413,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.white_bracelet_plus)),
    (LocationName.golden_road_2_first_chest,                                                LocationData(10408,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.curia_balm)),
    (LocationName.golden_road_2_second_chest,                                               LocationData(10414,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.skull_pendant)),
    (LocationName.golden_road_2_third_chest,                                                LocationData(10368,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.aion_bow)),
    (LocationName.golden_road_2_fourth_chest,                                               LocationData(10410,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.gaia_greaves)),
    (LocationName.golden_road_2_fifth_chest,                                                LocationData(10409,    CheckTypeName.chest,              RegionName.golden_road,                         ItemName.all_sepith_100_50)),
    ### Regroup Area
    (LocationName.regroup_area_chest,                                                       LocationData(10415,    CheckTypeName.chest,              RegionName.regroup_area,                        ItemName.entrance_exam_results)),

    # Estelle's Crafts
    # (LocationName.estelle_craft_unlock_level_1_morale,                                      LocationData(100000,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_true_comet,                                  LocationData(100001,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_true_hard_break,                             LocationData(100002,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_true_hurricane,                              LocationData(100003,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_taunt,                                       LocationData(100004,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_chain_3,                                     LocationData(100005,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_true_pummel,                                 LocationData(100006,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_true_barrage,                                LocationData(100007,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_1_wheel_of_time,                               LocationData(100008,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_95_supreme_hurricane,                          LocationData(100009,   CheckTypeName.craft,              RegionName.level_95,                            ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_112_supreme_comet,                             LocationData(100010,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_120_true_wheel_of_time,                        LocationData(100011,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.estelle_progressive_craft)),
    # (LocationName.estelle_craft_unlock_level_127_supreme_hard_break,                        LocationData(100012,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.estelle_progressive_craft)),

    ### Joshua's Crafts
    (LocationName.joshua_craft_unlock_level_1_true_dual_strike,                             LocationData(100013,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_true_flicker,                                 LocationData(100014,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_true_cloak_and_dagger,                        LocationData(100015,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_evil_eye_ex,                                  LocationData(100016,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_taunt,                                        LocationData(100017,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_chain_3,                                      LocationData(100018,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_true_sever,                                   LocationData(100019,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_true_black_fang,                              LocationData(100020,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_1_phantom_raid,                                 LocationData(100021,   CheckTypeName.craft,              RegionName.level_90_joshua,                            ItemName.joshua_progressive_craft)),
    (LocationName.joshua_craft_unlock_level_95_supreme_dual_strike,                         LocationData(100022,   CheckTypeName.craft,              RegionName.level_95_joshua,                            ItemName.joshua_progressive_craft)),
    # (LocationName.joshua_craft_unlock_level_110_supreme_flicker,                            LocationData(100023,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.joshua_progressive_craft)),
    # (LocationName.joshua_craft_unlock_level_115_supreme_cloak_and_dagger,                   LocationData(100024,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.joshua_progressive_craft)),
    # (LocationName.joshua_craft_unlock_level_125_true_phantom_raid,                          LocationData(100025,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.joshua_progressive_craft)),
    # (LocationName.joshua_craft_unlock_level_128_supreme_evil_eye,                           LocationData(100026,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.joshua_progressive_craft)),

    ### Scherazard's Crafts
    # (LocationName.scherazard_craft_unlock_level_90_sylphen_whip_2,                          LocationData(100030,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_90_bind_whip_2,                             LocationData(100031,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_90_heavens_kiss,                            LocationData(100032,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_90_chain_3,                                 LocationData(100033,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_90_sadist_whip_2,                           LocationData(100034,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_90_judgment_card,                           LocationData(100035,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_98_fox_tail,                                LocationData(100036,   CheckTypeName.craft,              RegionName.level_103,                           ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_115_sylphen_whip_3,                         LocationData(100037,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_120_bind_whip_3,                            LocationData(100038,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.scherazard_progressive_craft)),
    # (LocationName.scherazard_craft_unlock_level_122_judgment_card_2,                        LocationData(100039,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.scherazard_progressive_craft)),

    ### Olivier's Crafts
    (LocationName.olivier_craft_unlock_level_1_quick_draw_2,                                LocationData(100040,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    (LocationName.olivier_craft_unlock_level_1_sniper_shot_2,                               LocationData(100041,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    (LocationName.olivier_craft_unlock_level_1_happy_trigger_2,                             LocationData(100042,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    (LocationName.olivier_craft_unlock_level_1_chain_3,                                     LocationData(100043,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    (LocationName.olivier_craft_unlock_level_1_howling_bullet_2,                            LocationData(100044,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    (LocationName.olivier_craft_unlock_level_1_requiem_hearts,                              LocationData(100045,   CheckTypeName.craft,              RegionName.level_90_olivier,                            ItemName.olivier_progressive_craft)),
    # (LocationName.olivier_craft_unlock_level_105_sniper_shot_3,                             LocationData(100046,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.olivier_progressive_craft)),
    # (LocationName.olivier_craft_unlock_level_116_happy_trigger_3,                           LocationData(100047,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.olivier_progressive_craft)),
    # (LocationName.olivier_craft_unlock_level_124_requiem_hearts_2,                          LocationData(100048,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.olivier_progressive_craft)),

    ### Kloe's Crafts
    (LocationName.kloe_craft_unlock_level_1_kaempfer_2,                                     LocationData(100055,   CheckTypeName.craft,              RegionName.level_90_kloe,                            ItemName.kloe_progressive_craft)),
    (LocationName.kloe_craft_unlock_level_1_sturm_2,                                        LocationData(100056,   CheckTypeName.craft,              RegionName.level_90_kloe,                            ItemName.kloe_progressive_craft)),
    (LocationName.kloe_craft_unlock_level_1_chain_3,                                        LocationData(100057,   CheckTypeName.craft,              RegionName.level_90_kloe,                            ItemName.kloe_progressive_craft)),
    (LocationName.kloe_craft_unlock_level_1_lichtkreis_2,                                   LocationData(100058,   CheckTypeName.craft,              RegionName.level_90_kloe,                            ItemName.kloe_progressive_craft)),
    (LocationName.kloe_craft_unlock_level_1_sanctus_nova,                                   LocationData(100059,   CheckTypeName.craft,              RegionName.level_90_kloe,                            ItemName.kloe_progressive_craft)),
    # (LocationName.kloe_craft_unlock_level_118_sturm_3,                                      LocationData(100060,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.kloe_progressive_craft)),
    # (LocationName.kloe_craft_unlock_level_124_lichtkreis_3,                                 LocationData(100061,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.kloe_progressive_craft)),

    ### Agate's Crafts
    # (LocationName.agate_craft_unlock_level_1_wild_rage_2,                                   LocationData(100062,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_flame_smash_2,                                 LocationData(100063,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_draguna_edge_2,                                LocationData(100064,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_spiral_edge_2,                                 LocationData(100065,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_chain_3,                                       LocationData(100066,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_beat_down_2,                                   LocationData(100067,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_final_break_2,                                 LocationData(100068,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_1_dragon_dive,                                   LocationData(100069,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_102_draguna_edge_3,                              LocationData(100070,   CheckTypeName.craft,              RegionName.level_103,                           ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_115_flame_smash_3,                               LocationData(100071,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_125_dragon_dive_2,                               LocationData(100072,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.agate_progressive_craft)),
    # (LocationName.agate_craft_unlock_level_128_spiral_edge_3,                               LocationData(100073,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.agate_progressive_craft)),

    ### Tita's Crafts
    (LocationName.tita_craft_unlock_level_1_smoke_cannon_2,                                 LocationData(100074,   CheckTypeName.craft,              RegionName.level_90_tita,                            ItemName.tita_progressive_craft)),
    (LocationName.tita_craft_unlock_level_1_vital_cannon_2,                                 LocationData(100075,   CheckTypeName.craft,              RegionName.level_90_tita,                            ItemName.tita_progressive_craft)),
    (LocationName.tita_craft_unlock_level_1_chain_3,                                        LocationData(100076,   CheckTypeName.craft,              RegionName.level_90_tita,                            ItemName.tita_progressive_craft)),
    (LocationName.tita_craft_unlock_level_1_cannon_impulse_2,                               LocationData(100077,   CheckTypeName.craft,              RegionName.level_90_tita,                            ItemName.tita_progressive_craft)),
    (LocationName.tita_craft_unlock_level_1_satellite_beam,                                 LocationData(100078,   CheckTypeName.craft,              RegionName.level_90_tita,                            ItemName.tita_progressive_craft)),
    # (LocationName.tita_craft_unlock_level_113_vital_cannon_3,                               LocationData(100079,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.tita_progressive_craft)),
    # (LocationName.tita_craft_unlock_level_124_satellite_beam_2,                             LocationData(100080,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.tita_progressive_craft)),
    # (LocationName.tita_craft_unlock_moon_door_1_orbal_gear,                                 LocationData(100081,   CheckTypeName.craft,              RegionName.jade_corridor_start,                 ItemName.tita_progressive_craft)),

    ### Zin's Crafts
    (LocationName.zin_craft_unlock_level_1_taunt,                                           LocationData(100082,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_true_distend,                                    LocationData(100083,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_true_composure,                                  LocationData(100084,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_true_smite,                                      LocationData(100085,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_thunder_god_kick,                                LocationData(100086,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_chain_3,                                         LocationData(100087,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_true_disable,                                    LocationData(100088,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_true_aural_blast,                                LocationData(100089,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    (LocationName.zin_craft_unlock_level_1_wrath_of_genbu,                                  LocationData(100090,   CheckTypeName.craft,              RegionName.level_90_zin,                            ItemName.zin_progressive_craft)),
    # (LocationName.zin_craft_unlock_level_110_supreme_composure,                             LocationData(100091,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.zin_progressive_craft)),
    # (LocationName.zin_craft_unlock_level_120_supreme_smite,                                 LocationData(100092,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.zin_progressive_craft)),
    # (LocationName.zin_craft_unlock_level_122_true_wrath_of_genbu,                           LocationData(100093,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.zin_progressive_craft)),
    # (LocationName.zin_craft_unlock_level_128_supreme_thunder_god_kick,                      LocationData(100094,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.zin_progressive_craft)),

    ### Kevin's Crafts
    (LocationName.kevin_craft_unlock_level_1_crossgear_rage,                                LocationData(100095,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_1_sacred_breath,                                 LocationData(100096,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_1_sacrifice_arrow,                               LocationData(100097,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_1_chain_3,                                       LocationData(100098,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_1_mortal_punishment,                             LocationData(100099,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_1_grail_sphere,                                  LocationData(100100,   CheckTypeName.craft,              RegionName.level_90_kevin,                            ItemName.kevin_progressive_craft)),
    (LocationName.kevin_craft_unlock_level_95_crossgear_rage_2,                             LocationData(100101,   CheckTypeName.craft,              RegionName.level_95_kevin,                            ItemName.kevin_progressive_craft)),
    # (LocationName.kevin_craft_unlock_level_109_sacred_breath_2,                             LocationData(100102,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.kevin_progressive_craft)),
    # (LocationName.kevin_craft_unlock_level_116_gorgon_arrow,                                LocationData(100103,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.kevin_progressive_craft)),
    # (LocationName.kevin_craft_unlock_level_126_mortal_punishment_2,                         LocationData(100104,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.kevin_progressive_craft)),
    # (LocationName.kevin_craft_unlock_chapter_4_end_spear_of_loa,                            LocationData(100105,   CheckTypeName.craft,              RegionName.chapter_4_end,                       ItemName.kevin_progressive_craft)),
    # (LocationName.kevin_craft_unlock_chapter_7_end_spear_of_ur,                             LocationData(100106,   CheckTypeName.craft,              RegionName.chapter_7_end,                       ItemName.kevin_progressive_craft)),

    ### Anelace's Crafts
    # (LocationName.anelace_craft_unlock_level_1_eight_leaf_blitz,                            LocationData(100107,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_1_swordwind_slash,                             LocationData(100108,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_1_fallen_leaves,                               LocationData(100109,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_1_petal_dance,                                 LocationData(100110,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_1_chain_3,                                     LocationData(100111,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_1_true_piercing_wave,                          LocationData(100112,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_98_whirlwind_dance,                            LocationData(100113,   CheckTypeName.craft,              RegionName.level_103,                           ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_118_true_eight_leaf_blitz,                     LocationData(100114,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_123_supreme_piercing_wave,                     LocationData(100115,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.anelace_progressive_craft)),
    # (LocationName.anelace_craft_unlock_level_128_true_swordwind_slash,                      LocationData(100116,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.anelace_progressive_craft)),

    ### Josette's Crafts
    (LocationName.josette_craft_unlock_level_1_stampede,                                    LocationData(100117,   CheckTypeName.craft,              RegionName.level_90_josette,                            ItemName.josette_progressive_craft)),
    (LocationName.josette_craft_unlock_level_1_anchor_flail,                                LocationData(100118,   CheckTypeName.craft,              RegionName.level_90_josette,                            ItemName.josette_progressive_craft)),
    (LocationName.josette_craft_unlock_level_1_chain_3,                                     LocationData(100119,   CheckTypeName.craft,              RegionName.level_90_josette,                            ItemName.josette_progressive_craft)),
    (LocationName.josette_craft_unlock_level_94_plunder,                                    LocationData(100120,   CheckTypeName.craft,              RegionName.level_95_josette,                            ItemName.josette_progressive_craft)),
    # (LocationName.josette_craft_unlock_level_111_orbal_bomb,                                LocationData(100121,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.josette_progressive_craft)),
    # (LocationName.josette_craft_unlock_sun_door_1_bobcat,                                   LocationData(100122,   CheckTypeName.craft,              RegionName.jade_corridor_expansion_area_1,      ItemName.josette_progressive_craft)),
    # (LocationName.josette_craft_unlock_sky_bandit_fight_bobcat_2,                           LocationData(100123,   CheckTypeName.craft,              RegionName.sky_bandit_fight,                    ItemName.josette_progressive_craft)),

    ### Richard's Crafts
    # (LocationName.richard_craft_unlock_level_1_luminous_ogre_slash,                         LocationData(100124,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_1_luminous_wheel,                              LocationData(100125,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_1_luminous_divider,                            LocationData(100126,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_1_chain_2,                                     LocationData(100127,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_1_afterglow_smasher,                           LocationData(100128,   CheckTypeName.craft,              RegionName.level_90,                            ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_102_chain_3,                                   LocationData(100129,   CheckTypeName.craft,              RegionName.level_103,                           ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_103_true_luminous_wheel,                       LocationData(100130,   CheckTypeName.craft,              RegionName.level_105,                           ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_114_true_luminous_ogre_slash,                  LocationData(100131,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_120_sakura_morning_moon,                       LocationData(100132,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.richard_progressive_craft)),
    # (LocationName.richard_craft_unlock_level_128_true_luminous_divider,                     LocationData(100133,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.richard_progressive_craft)),

    ### Mueller's Crafts
    (LocationName.mueller_craft_unlock_level_1_ragna_bind,                                  LocationData(100134,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_1_hound_gale,                                  LocationData(100135,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_1_blade_dancer,                                LocationData(100136,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_1_mirage_edge,                                 LocationData(100137,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_1_chain_1,                                     LocationData(100138,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_1_righteous_witness,                           LocationData(100139,   CheckTypeName.craft,              RegionName.level_90_mueller,                            ItemName.mueller_progressive_craft)),
    (LocationName.mueller_craft_unlock_level_96_chain_2,                                    LocationData(100140,   CheckTypeName.craft,              RegionName.level_103_mueller,                           ItemName.mueller_progressive_craft)),
    # (LocationName.mueller_craft_unlock_level_115_chain_3,                                   LocationData(100141,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.mueller_progressive_craft)),
    # (LocationName.mueller_craft_unlock_level_116_hound_gale_2,                              LocationData(100142,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.mueller_progressive_craft)),
    # (LocationName.mueller_craft_unlock_level_124_true_righteous_witness,                    LocationData(100143,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.mueller_progressive_craft)),
    # (LocationName.mueller_craft_unlock_level_127_blade_dancer_2,                            LocationData(100144,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.mueller_progressive_craft)),

    ### Julia's Crafts
    (LocationName.julia_craft_unlock_level_1_lanzenreiter,                                  LocationData(100145,   CheckTypeName.craft,              RegionName.level_90_julia,                            ItemName.julia_progressive_craft)),
    (LocationName.julia_craft_unlock_level_1_mirageberg,                                    LocationData(100146,   CheckTypeName.craft,              RegionName.level_90_julia,                            ItemName.julia_progressive_craft)),
    (LocationName.julia_craft_unlock_level_1_chain_2,                                       LocationData(100147,   CheckTypeName.craft,              RegionName.level_90_julia,                            ItemName.julia_progressive_craft)),
    (LocationName.julia_craft_unlock_level_1_trinity_kleis,                                 LocationData(100148,   CheckTypeName.craft,              RegionName.level_90_julia,                            ItemName.julia_progressive_craft)),
    (LocationName.julia_craft_unlock_level_94_attack_orders,                                LocationData(100149,   CheckTypeName.craft,              RegionName.level_95_julia,                            ItemName.julia_progressive_craft)),
    (LocationName.julia_craft_unlock_level_99_chain_3,                                      LocationData(100150,   CheckTypeName.craft,              RegionName.level_103_julia,                           ItemName.julia_progressive_craft)),
    # (LocationName.julia_craft_unlock_level_112_lanzenreiter_2,                              LocationData(100151,   CheckTypeName.craft,              RegionName.level_116,                           ItemName.julia_progressive_craft)),
    # (LocationName.julia_craft_unlock_level_123_pentagrammic_kleis,                          LocationData(100152,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.julia_progressive_craft)),
    # (LocationName.julia_craft_unlock_level_126_mirageberg_2,                                LocationData(100153,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.julia_progressive_craft)),

    ### Ries's Crafts
    (LocationName.ries_craft_unlock_level_1_arc_fencer,                                     LocationData(100154,   CheckTypeName.craft,              RegionName.level_90_ries,                            ItemName.ries_progressive_craft)),
    (LocationName.ries_craft_unlock_level_1_holy_blessing,                                  LocationData(100155,   CheckTypeName.craft,              RegionName.level_90_ries,                            ItemName.ries_progressive_craft)),
    (LocationName.ries_craft_unlock_level_1_chain_1,                                        LocationData(100156,   CheckTypeName.craft,              RegionName.level_90_ries,                            ItemName.ries_progressive_craft)),
    (LocationName.ries_craft_unlock_level_100_chain_2,                                      LocationData(100157,   CheckTypeName.craft,              RegionName.level_105_ries,                           ItemName.ries_progressive_craft)),
    # (LocationName.ries_craft_unlock_level_105_thousand_sparrows,                            LocationData(100158,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.ries_progressive_craft)),
    # (LocationName.ries_craft_unlock_level_118_chain_3,                                      LocationData(100159,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.ries_progressive_craft)),
    # (LocationName.ries_craft_unlock_level_119_arc_fencer_2,                                 LocationData(100160,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.ries_progressive_craft)),
    # (LocationName.ries_craft_unlock_level_122_heavenly_sphere,                              LocationData(100161,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.ries_progressive_craft)),
    # (LocationName.ries_craft_unlock_level_127_infinity_sparrows,                            LocationData(100162,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.ries_progressive_craft)),
    (LocationName.ries_craft_unlock_chapter_1_end_heavenly_strike,                          LocationData(100163,   CheckTypeName.craft,              RegionName.jade_corridor_post_boss,             ItemName.ries_progressive_craft)),

    ### Renne's Crafts
    # (LocationName.renne_craft_unlock_level_1_calamity_throw,                                LocationData(100164,   CheckTypeName.craft,              RegionName.level_95,                            ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_1_blood_circle,                                  LocationData(100165,   CheckTypeName.craft,              RegionName.level_95,                            ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_1_rennede,                                       LocationData(100166,   CheckTypeName.craft,              RegionName.level_95,                            ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_93_chain_1,                                      LocationData(100167,   CheckTypeName.craft,              RegionName.level_95,                            ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_105_chain_2,                                     LocationData(100168,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_110_blood_circle_2,                              LocationData(100169,   CheckTypeName.craft,              RegionName.level_111,                           ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_124_calamity_throw_2,                            LocationData(100170,   CheckTypeName.craft,              RegionName.level_124,                           ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_level_129_chain_3,                                     LocationData(100171,   CheckTypeName.craft,              RegionName.level_133,                           ItemName.renne_progressive_craft)),
    # (LocationName.renne_craft_unlock_star_door_10_pater_mater,                              LocationData(100172,   CheckTypeName.craft,              RegionName.star_door_10,                        ItemName.renne_progressive_craft)),

    # (LocationName.scythe_unlock_first_plane,                                                LocationData(110000,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_second_plane,                                               LocationData(110001,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_third_plane,                                                LocationData(110002,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_fourth_plane_1,                                             LocationData(110003,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_fourth_plane_2,                                             LocationData(110004,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_fifth_plane_1,                                              LocationData(110005,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_fifth_plane_2,                                              LocationData(110006,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_sixth_plane_1,                                              LocationData(110007,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_sixth_plane_2,                                              LocationData(110008,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_phatasmagoria,                                              LocationData(110009,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),
    # (LocationName.scythe_unlock_abyss,                                                      LocationData(110010,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_scythe)),

    # (LocationName.whip_unlock_first_plane,                                                  LocationData(110011,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_second_plane,                                                 LocationData(110012,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_third_plane,                                                  LocationData(110013,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_fourth_plane_1,                                               LocationData(110014,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_fourth_plane_2,                                               LocationData(110015,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_fifth_plane,                                                  LocationData(110016,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_sixth_plane,                                                  LocationData(110017,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_phatasmagoria,                                                LocationData(110018,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),
    # (LocationName.whip_unlock_abyss,                                                        LocationData(110019,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_whip)),

    # (LocationName.katana_unlock_first_plane,                                                LocationData(110020,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_second_plane,                                               LocationData(110021,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_third_plane,                                                LocationData(110022,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_fourth_plane_1,                                             LocationData(110023,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_fourth_plane_2,                                             LocationData(110024,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_fifth_plane_1,                                              LocationData(110025,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_fifth_plane_2,                                              LocationData(110026,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_sixth_plane_1,                                              LocationData(110027,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_sixth_plane_2,                                              LocationData(110028,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_phatasmagoria,                                              LocationData(110029,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),
    # (LocationName.katana_unlock_abyss,                                                      LocationData(110030,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_katana)),

    (LocationName.gauntlets_unlock_first_plane,                                             LocationData(110031,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    (LocationName.gauntlets_unlock_second_plane,                                            LocationData(110032,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_gauntlets)),
    (LocationName.gauntlets_unlock_third_plane,                                             LocationData(110033,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_fourth_plane_1,                                          LocationData(110034,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_fourth_plane_2,                                          LocationData(110035,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_fifth_plane,                                             LocationData(110036,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_sixth_plane_1,                                           LocationData(110037,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_sixth_plane_2,                                           LocationData(110038,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_phatasmagoria,                                           LocationData(110039,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),
    # (LocationName.gauntlets_unlock_abyss,                                                   LocationData(110040,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gauntlets)),

    (LocationName.twinswords_unlock_first_plane,                                            LocationData(110041,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    (LocationName.twinswords_unlock_second_plane,                                           LocationData(110042,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_twinswords)),
    (LocationName.twinswords_unlock_third_plane_1,                                          LocationData(110043,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_twinswords)),
    (LocationName.twinswords_unlock_third_plane_2,                                          LocationData(110044,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_fourth_plane_1,                                         LocationData(110045,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_fourth_plane_2,                                         LocationData(110046,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_fifth_plane,                                            LocationData(110047,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_sixth_plane,                                            LocationData(110048,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_phatasmagoria,                                          LocationData(110049,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),
    # (LocationName.twinswords_unlock_abyss,                                                  LocationData(110050,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_twinswords)),

    (LocationName.gun_unlock_first_plane,                                                   LocationData(110051,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    (LocationName.gun_unlock_second_plane,                                                  LocationData(110052,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_gun)),
    (LocationName.gun_unlock_third_plane_1,                                                 LocationData(110053,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_gun)),
    (LocationName.gun_unlock_third_plane_2,                                                 LocationData(110054,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_gun)),
    # (LocationName.gun_unlock_fourth_plane,                                                  LocationData(110055,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_fifth_plane_1,                                                 LocationData(110056,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_fifth_plane_2,                                                 LocationData(110057,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_sixth_plane_1,                                                 LocationData(110058,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_sixth_plane_2,                                                 LocationData(110059,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_phatasmagoria,                                                 LocationData(110060,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),
    # (LocationName.gun_unlock_abyss,                                                         LocationData(110061,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_gun)),

    (LocationName.greatsword_unlock_first_plane,                                            LocationData(110062,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    (LocationName.greatsword_unlock_second_plane,                                           LocationData(110063,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_greatsword)),
    (LocationName.greatsword_unlock_third_plane,                                            LocationData(110064,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_greatsword)),
    (LocationName.greatsword_unlock_fourth_plane_1,                                         LocationData(110065,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_fourth_plane_2,                                         LocationData(110066,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_fifth_plane,                                            LocationData(110067,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_sixth_plane_1,                                          LocationData(110068,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_sixth_plane_2,                                          LocationData(110069,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_phatasmagoria,                                          LocationData(110070,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),
    # (LocationName.greatsword_unlock_abyss,                                                  LocationData(110071,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_greatsword)),

    # (LocationName.staff_unlock_first_plane,                                                 LocationData(110072,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_second_plane,                                                LocationData(110073,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_third_plane,                                                 LocationData(110074,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_fourth_plane_1,                                              LocationData(110075,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_fourth_plane_2,                                              LocationData(110076,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_fifth_plane,                                                 LocationData(110077,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_sixth_plane_1,                                               LocationData(110078,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_sixth_plane_2,                                               LocationData(110079,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_phatasmagoria,                                               LocationData(110080,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),
    # (LocationName.staff_unlock_abyss,                                                       LocationData(110081,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_staff)),

    (LocationName.crossbow_unlock_first_plane,                                              LocationData(110082,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    (LocationName.crossbow_unlock_second_plane,                                             LocationData(110083,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_crossbow)),
    (LocationName.crossbow_unlock_third_plane_1,                                            LocationData(110084,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_crossbow)),
    (LocationName.crossbow_unlock_third_plane_2,                                            LocationData(110085,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_fourth_plane_1,                                           LocationData(110086,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_fourth_plane_2,                                           LocationData(110087,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_fifth_plane,                                              LocationData(110088,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_sixth_plane_1,                                            LocationData(110089,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_sixth_plane_2,                                            LocationData(110090,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_gehanna,                                                  LocationData(110091,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),
    # (LocationName.crossbow_unlock_phatasmagoria,                                            LocationData(110092,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_crossbow)),

    (LocationName.templar_sword_unlock_first_plane,                                         LocationData(110093,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    (LocationName.templar_sword_unlock_second_plane,                                        LocationData(110094,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_templar_sword)),
    (LocationName.templar_sword_unlock_third_plane_1,                                       LocationData(110095,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_templar_sword)),
    (LocationName.templar_sword_unlock_third_plane_2,                                       LocationData(110096,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_fourth_plane,                                        LocationData(110097,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_fifth_plane_1,                                       LocationData(110098,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_fifth_plane_2,                                       LocationData(110099,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_sixth_plane,                                         LocationData(110100,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_gehanna,                                             LocationData(110101,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),
    # (LocationName.templar_sword_unlock_phatasmagoria,                                       LocationData(110102,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_templar_sword)),

    (LocationName.orbal_cannon_unlock_first_plane,                                          LocationData(110103,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    (LocationName.orbal_cannon_unlock_second_plane_1,                                       LocationData(110104,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_orbal_cannon)),
    (LocationName.orbal_cannon_unlock_second_plane_2,                                       LocationData(110105,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_orbal_cannon)),
    (LocationName.orbal_cannon_unlock_third_plane,                                          LocationData(110106,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_fourth_plane_1,                                       LocationData(110107,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_fourth_plane_2,                                       LocationData(110108,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_fifth_plane,                                          LocationData(110109,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_sixth_plane_1,                                        LocationData(110110,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_sixth_plane_2,                                        LocationData(110111,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_phatasmagoria,                                        LocationData(110112,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),
    # (LocationName.orbal_cannon_unlock_abyss,                                                LocationData(110113,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_orbal_cannon)),

    (LocationName.rapier_unlock_first_plane,                                                LocationData(110114,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    (LocationName.rapier_unlock_second_plane_1,                                             LocationData(110115,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_rapier)),
    (LocationName.rapier_unlock_second_plane_2,                                             LocationData(110116,   CheckTypeName.weapon,             RegionName.night_grancel_south,                 ItemName.progressive_rapier)),
    (LocationName.rapier_unlock_third_plane,                                                LocationData(110117,   CheckTypeName.weapon,             RegionName.grancel_castle_basement_post_boss,   ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_fourth_plane_1,                                             LocationData(110118,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_fourth_plane_2,                                             LocationData(110119,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_fifth_plane,                                                LocationData(110120,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_sixth_plane_1,                                              LocationData(110121,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_sixth_plane_2,                                              LocationData(110122,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_phatasmagoria,                                              LocationData(110123,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
    # (LocationName.rapier_unlock_abyss,                                                      LocationData(110124,   CheckTypeName.weapon,             RegionName.jade_corridor_start,                 ItemName.progressive_rapier)),
])

def _get_craft_locations(character_name: str) -> Dict[str, LocationData]:
    """
    Get the craft locations for a given character.
    """
    return {
        location_name: location_data for location_name, location_data in location_table.items() if
        (
            location_data.check_type == CheckTypeName.craft
            and location_name.lower().startswith(character_name)
        )
    }


estelle_craft_locations: Dict[str, LocationData] = _get_craft_locations("estelle")
joshua_craft_locations: Dict[str, LocationData] = _get_craft_locations("joshua")
scherazard_craft_locations: Dict[str, LocationData] = _get_craft_locations("scherazard")
olivier_craft_locations: Dict[str, LocationData] = _get_craft_locations("olivier")
kloe_craft_locations: Dict[str, LocationData] = _get_craft_locations("kloe")
agate_craft_locations: Dict[str, LocationData] = _get_craft_locations("agate")
tita_craft_locations: Dict[str, LocationData] = _get_craft_locations("tita")
zin_craft_locations: Dict[str, LocationData] = _get_craft_locations("zin")
kevin_craft_locations: Dict[str, LocationData] = _get_craft_locations("kevin")
anelace_craft_locations: Dict[str, LocationData] = _get_craft_locations("anelace")
josette_craft_locations: Dict[str, LocationData] = _get_craft_locations("josette")
richard_craft_locations: Dict[str, LocationData] = _get_craft_locations("richard")
mueller_craft_locations: Dict[str, LocationData] = _get_craft_locations("mueller")
julia_craft_locations: Dict[str, LocationData] = _get_craft_locations("julia")
ries_craft_locations: Dict[str, LocationData] = _get_craft_locations("ries")
renne_craft_locations: Dict[str, LocationData] = _get_craft_locations("renne")

craft_locations: Dict[str, LocationData] = {
    **estelle_craft_locations,
    **joshua_craft_locations,
    **scherazard_craft_locations,
    **olivier_craft_locations,
    **kloe_craft_locations,
    **agate_craft_locations,
    **tita_craft_locations,
    **zin_craft_locations,
    **kevin_craft_locations,
    **anelace_craft_locations,
    **josette_craft_locations,
    **richard_craft_locations,
    **mueller_craft_locations,
    **julia_craft_locations,
    **ries_craft_locations,
    **renne_craft_locations,
}

character_name_to_id = {
    "estelle": 0,
    "joshua": 1,
    "scherazard": 2,
    "olivier": 3,
    "kloe": 4,
    "agate": 5,
    "tita": 6,
    "zin": 7,
    "kevin": 8,
    "anelace": 9,
    "josette": 10,
    "richard": 11,
    "mueller": 12,
    "julia": 13,
    "ries": 14,
    "renne": 15
}
craft_location_id_to_character_id_and_level_threshold = {}
event_craft_location_id_to_character_id_and_craft_id = {}
for craft in craft_locations:
    # Parse the level threshold and character from the craft name to build the above table
    character_name = craft.split(" ")[0].lower()
    character_id = character_name_to_id[character_name]
    level_match = re.search(r'\(Level (\d+)\)', craft)
    if level_match:
        level_threshold = int(level_match.group(1))
        craft_location_id_to_character_id_and_level_threshold[craft_locations[craft].flag] = (character_id, level_threshold)
    else:
        craft_name = craft.split(" - ", 1)[1]
        craft_id = craft_name_to_id[craft_name]
        event_craft_location_id_to_character_id_and_craft_id[craft_locations[craft].flag] = (character_id, craft_id)


def _get_default_quartz() -> Dict[str, str]:
    return {
        location_name: location_data.vanilla_item for location_name, location_data in location_table.items() if
        (
            location_data.check_type == CheckTypeName.character_quartz
        )
    }


default_sealing_stone_quartz = _get_default_quartz()

location_id_to_name = {location_data.flag: location_name for location_name, location_data in location_table.items()}
