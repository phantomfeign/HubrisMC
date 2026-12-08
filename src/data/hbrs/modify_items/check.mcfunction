execute if items entity @s container.* #hbrs:needs_replacement_adjustment run function hbrs:misc/modify_items/process/replacements

execute if items entity @s container.* #hbrs:needs_stack_adjustments[!max_stack_size=64] run function hbrs:misc/modify_items/process/stack_sizes

execute if items entity @s container.* #hbrs:needs_general_adjustment[!custom_data={adjusted_item:1b}] run function hbrs:misc/modify_items/process/transforms

execute if items entity @s container.* minecraft:potion[potion_contents={potion:"minecraft:water"},!max_stack_size=64] run function hbrs:misc/modify_items/process/water_bottle

execute if items entity @s container.* minecraft:arrow[minecraft:equippable={slot:"saddle"}] run return run function hbrs:misc/modify_items/process/arrow

advancement revoke @s only hbrs:food/stack_sizes
