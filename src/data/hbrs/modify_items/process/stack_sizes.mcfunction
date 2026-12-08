#thanks to klei wright for this code ILY never listen to the haters
#honey
execute if items entity @s container.* minecraft:honey_bottle[!max_stack_size=64] run loot give @s loot hbrs:food/honey_bottle
execute if items entity @s container.* minecraft:honey_bottle[!max_stack_size=64] run clear @s minecraft:honey_bottle[!max_stack_size=64] 1

#egg
function hbrs:misc/modify_items/stack_fix_macro {item:"minecraft:egg"}
function hbrs:misc/modify_items/stack_fix_macro {item:"minecraft:brown_egg"}
function hbrs:misc/modify_items/stack_fix_macro {item:"minecraft:blue_egg"}
function hbrs:misc/modify_items/stack_fix_macro {item:"minecraft:milk_bucket"}

execute if items entity @s container.* #hbrs:needs_stack_adjustments[!max_stack_size=64] run function hbrs:misc/modify_items/check
