from layout import Layout


items = Layout(
    layout = [
        ['leather_helmet', 'chainmail_helmet', 'iron_helmet', 'diamond_helmet', 'golden_helmet', 'flint_and_steel', 'flint', 'coal', 'string', 'wheat_seeds', 'apple', 'golden_apple', 'egg', 'sugar', 'snowball', ''],
        ['leather_chestplate', 'chainmail_chestplate', 'iron_chestplate', 'diamond_chestplate', 'golden_chestplate', 'bow', 'brick', 'iron_ingot', 'feather', 'wheat', 'painting', 'sugar_cane', 'bone', '', 'slime_ball', ''],
        ['leather_leggings', 'chainmail_leggings', 'iron_leggings', 'diamond_leggings', 'golden_leggings', 'arrow', '', 'gold_ingot', 'gunpowder', 'bread', 'oak_sign', 'oak_door', 'iron_door', '', '', ''],
        ['leather_boots', 'chainmail_boots', 'iron_boots', 'diamond_boots', 'golden_boots', 'stick', '', 'diamond', 'redstone', 'clay_ball', 'paper', 'book', 'map', '', '', ''],
        ['wooden_sword', 'stone_sword', 'iron_sword', 'diamond_sword', 'golden_sword', 'fishing_rod', '', 'bowl', 'mushroom_stew', 'glowstone_dust', 'bucket', 'water_bucket', 'lava_bucket', 'milk_bucket', 'ink_sac', 'gray_dye'],
        ['wooden_shovel', 'stone_shovel', 'iron_shovel', 'diamond_shovel', 'golden_shovel', 'fishing_rod_cast', 'repeater', 'porkchop', 'cooked_beef', '', '', '', 'cookie', 'shears', 'red_dye', 'pink_dye'],
        ['wooden_pickaxe', 'stone_pickaxe', 'iron_pickaxe', 'diamond_pickaxe', 'golden_pickaxe', '', '', 'leather', 'saddle', '', '', '', '', '', 'green_dye', 'lime_dye'],
        ['wooden_axe', 'stone_axe', 'iron_axe', 'diamond_axe', 'golden_axe', '', '', '', '', '', '', '', '', '', 'brown_dye', 'yellow_dye'],
        ['wooden_hoe', 'stone_hoe', 'iron_hoe', 'diamond_hoe', 'golden_hoe', '', '', 'minecart', 'oak_boat', '', '', '', '', '', 'lapis_lazuli', 'light_blue_dye'],
        ['', '', '', '', '', '', '', 'chest_minecart', '', '', '', '', '', '',  'purple_dye', 'pink_dye'],
        ['', '', '', '', '', '', '', 'furnace_minecart', '', '', '', '', '', '', 'cyan_dye', 'orange_dye'],
        ['', '', '', '', '', '', '', '', '', '', '', '', '', '', 'light_gray', 'bone_meal'],
        [],
        [],
        ['music_disc_13', 'music_disc_cat'],
        []
    ]
)

'''
Notes:
    "fish" is removed in newer versions of Minecraft in favor of the newer
    more specific kinds, like Salmon or Cod.

    In modern Minecraft every compass has a texture for every indiviual direction
    it can point to. In old Minecraft it has just one with the pointer being
    added later. So copying the compass texture is harder and requires a more
    sophisticated solution.

    The same thing goes for the clock as with the compass, but with time
    indicator.


Fix list:
compass
clock
fish
'''
