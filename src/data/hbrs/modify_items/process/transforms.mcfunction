#fireball
execute if items entity @s container.* minecraft:fire_charge[!custom_data={adjusted_item:1b}] run loot give @s loot hbrs:misc/fire_charge

execute if items entity @s container.* minecraft:fire_charge[!custom_data={adjusted_item:1b}] run clear @s minecraft:fire_charge[!custom_data={adjusted_item:1b}] 1

#breeze rod
execute if items entity @s container.* minecraft:breeze_rod[!custom_data={adjusted_item:1b}] run loot give @s loot hbrs:misc/breeze_rod

execute if items entity @s container.* minecraft:breeze_rod[!custom_data={adjusted_item:1b}] run clear @s minecraft:breeze_rod[!custom_data={adjusted_item:1b}] 1

#brown mushroom
execute if items entity @s container.* minecraft:brown_mushroom run loot give @s loot hbrs:food/brown_mushroom

execute if items entity @s container.* minecraft:brown_mushroom run clear @s minecraft:brown_mushroom 1

#red mushroom
execute if items entity @s container.* minecraft:red_mushroom run loot give @s loot hbrs:food/red_mushroom 

execute if items entity @s container.* minecraft:red_mushroom run clear @s minecraft:red_mushroom 1

#retrigger
execute if items entity @s container.* #hbrs:needs_general_adjustment[!custom_data={adjusted_item:1b}] run function hbrs:misc/modify_items/check


