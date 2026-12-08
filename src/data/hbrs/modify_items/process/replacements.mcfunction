#tropical fish
execute if items entity @s container.* minecraft:tropical_fish run give @s minecraft:tropical_fish_spawn_egg\
[minecraft:item_name="Tropical Fish",minecraft:item_model="minecraft:tropical_fish"]

execute if items entity @s container.* minecraft:tropical_fish run clear @s minecraft:tropical_fish 1

#redo
execute if items entity @s container.* #hbrs:needs_replacement_adjustment run function hbrs:misc/modify_items/check
