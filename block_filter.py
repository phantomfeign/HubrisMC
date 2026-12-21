from beet import Context


# --- Wood & Stone ---
OVERWORLD_WOOD_TYPES = [
    "oak",
    "spruce",
    "birch",
    "jungle",
    "acacia",
    "dark_oak",
    "pale_oak",
    "mangrove",
    "cherry",
    "bamboo"
]

NETHER_WOOD_TYPES = [
    "crimson",
    "warped"
]

WOOD_TYPES = OVERWORLD_WOOD_TYPES + NETHER_WOOD_TYPES

WOOD_SHAPES = [
    "stairs",
    "slab"
]

STONE_TYPES = [
    "stone",
    "cobblestone",
    "mossy_cobblestone",
    "stone_brick",
    "mossy_stone_brick",
    "granite",
    "polished_granite",
    "diorite",
    "polished_diorite",
    "andesite",
    "polished_andesite",
    "cobbled_deepslate",
    "polished_deepslate",
    "deepslate_brick",
    "deepslate_tile",
    "tuff",
    "polished_tuff",
    "tuff_brick",
    "brick",
    "mud_brick",
    "resin_brick",
    "sandstone",
    "smooth_sandstone",
    "red_sandstone",
    "smooth_red_sandstone",
    "nether_brick",
    "red_nether_brick",
    "blackstone",
    "polished_blackstone",
    "polished_blackstone_brick",
    "end_stone_brick",
    "purpur",
    "quartz",
    "smooth_quartz",
    "prismarine",
    "prismarine_brick",
    "dark_prismarine"
]


# --- Tools, Armor & Combat ---
TOOL_TIERS = ["wooden", "stone", "copper", "iron", "golden", "diamond"]
TOOLS = ["spear", "sword", "pickaxe", "axe", "shovel", "hoe"]

ARMOR_TIERS = ["leather", "copper", "iron", "golden", "diamond"]
ARMOR_PIECES = ["helmet", "chestplate", "leggings", "boots"]

NETHERITE_ITEMS = ["horse_armor"] + TOOLS + ARMOR_PIECES

COMBAT_AND_UTILITY = [
    "bow",
    "crossbow",
    "arrow",
    "shield",
    "mace",
    "turtle_helmet",
    "flint_and_steel",
    "shears",
    "fishing_rod",
    "lead",
    "spyglass",
    "compass"
]


# --- Crafting, Food & Brewing ---
FOOD_AND_BREWING = [
    "bread",
    "cookie",
    "cake",
    "pumpkin_pie",
    "mushroom_stew",
    "beetroot_soup",
    "suspicious_stew",
    "golden_apple",
    "golden_carrot",
    "melon",
    "honey_bottle",
    "glass_bottle",
    "ender_eye"
]

WORKSTATIONS_AND_STORAGE = [
    "furnace",
    "smoker",
    "campfire",
    "cauldron",
    "brewing_stand",
    "enchanting_table",
    "copper_chest"
]

REDSTONE = [
    "comparator",
    "hopper",
    "repeater"
]

DECORATION_AND_BLOCKS = [
    "copper_torch",
    "glow_item_frame",
    "end_rod",
    "conduit",
    "lodestone",
    "nether_brick",
    "bamboo_planks",
    "bamboo_mosaic"
]

FIREWORKS = [
    "firework_rocket_simple",
    "firework_star",
    "firework_star_fade"
]

NETHERITE_AND_GOLD_MATERIALS = [
    "netherite_ingot",
    "netherite_upgrade_smithing_template",
    "gold_nugget",
    "gold_ingot_from_nuggets",
    "gold_ingot_from_gold_block"
]

SINGLE_RECIPES = (
    COMBAT_AND_UTILITY
    + FOOD_AND_BREWING
    + WORKSTATIONS_AND_STORAGE
    + REDSTONE
    + DECORATION_AND_BLOCKS
    + FIREWORKS
    + NETHERITE_AND_GOLD_MATERIALS
)


def build_blocked_patterns() -> list[str]:
    recipe_patterns = [
        # bundles (regular + all 16 colors)
        r"([^/]+_)?bundle",
        # cooking and smelting
        r"(cooked_[^/]+|baked_potato|dried_kelp)(_from_(smelting|smoking|campfire_cooking))?",
        r"quartz(_from_blasting)?",
        # misc multi-variant recipes
        r"rabbit_stew_from_(brown|red)_mushroom",
        r"(powered_|activator_|detector_)?rail",
        r"mossy_(cobblestone|stone_bricks)_from_(moss_block|vine)",
        r"(copper_|iron_)?chain"
    ]

    # wood stairs, slabs, and pressure plates
    for wood in WOOD_TYPES:
        for shape in WOOD_SHAPES:
            recipe_patterns.append(f"{wood}_{shape}")

    for shape in WOOD_SHAPES:
        recipe_patterns.append(f"bamboo_mosaic_{shape}")

    for wood in OVERWORLD_WOOD_TYPES:
        recipe_patterns.append(f"{wood}_pressure_plate")

    # stone stairs and slabs (crafting + stonecutting)
    for stone in STONE_TYPES:
        for shape in WOOD_SHAPES:
            recipe_patterns.append(rf"{stone}_{shape}(_from_[^/]+_stonecutting)?")

    # tools, armor, and netherite smithing
    for tier in TOOL_TIERS:
        for tool in TOOLS:
            recipe_patterns.append(f"{tier}_{tool}")

    for tier in ARMOR_TIERS:
        for piece in ARMOR_PIECES:
            recipe_patterns.append(f"{tier}_{piece}")

    for item in NETHERITE_ITEMS:
        recipe_patterns.append(f"netherite_{item}_smithing")

    # metal smelting (iron/gold in furnace + blast furnace; copper in blast furnace only)
    for metal in ["iron", "gold"]:
        for method in ["smelting", "blasting"]:
            recipe_patterns.append(f"{metal}_ingot_from_{method}_raw_{metal}")
            recipe_patterns.append(f"{metal}_ingot_from_{method}_{metal}_ore")
            recipe_patterns.append(f"{metal}_ingot_from_{method}_deepslate_{metal}_ore")

    recipe_patterns.append("copper_ingot_from_blasting_raw_copper")
    recipe_patterns.append("copper_ingot_from_blasting_copper_ore")
    recipe_patterns.append("copper_ingot_from_blasting_deepslate_copper_ore")

    # single-name recipes
    for recipe in SINGLE_RECIPES:
        recipe_patterns.append(recipe)

    blocked = [r"^advancement/.+\.json$"]
    for pattern in recipe_patterns:
        blocked.append(rf"^recipe/{pattern}\.json$")

    return blocked


def beet_default(ctx: Context):
    block_entries = []
    for pattern in build_blocked_patterns():
        block_entries.append({
            "namespace": "minecraft",
            "path": pattern
        })

    ctx.data.mcmeta.data["filter"] = {
        "block": block_entries
    }
