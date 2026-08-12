# Cross-cultural menu-design scenarios

These are fully synthetic workflow examples. They demonstrate that Kitchen
Helper designs a coherent meal, rather than trying to use every ingredient or
simply repeating favourites. They are not recipes, nutrition prescriptions, or
individual food-suitability decisions.

## How to read an example

Each scenario moves through the same portable flow:

1. Use only the context the user has confirmed for this meal.
2. Treat the inventory as possibilities, not a checklist to empty.
3. Compose a balanced table: an energy base, a protein component, and plant
   components, with practical contrast in colour, texture, temperature, and
   cooking method.
4. Explain why an ingredient is deliberately saved or offered as a swap.
5. Ask for confirmation. A final card is produced only after the user confirms
   the selected menu.

The examples use Chinese culinary composition as one source of design thinking
-- warm with fresh, clear flavours, and an intentional mix of textures -- while
respecting the household's own food culture.

## Scenario A: Chinese family weekday supper

### Confirmed meal context

```json
{
  "scenario_id": "synthetic-chinese-weekday-01",
  "people": 3,
  "occasion": "weekday supper",
  "time_available_minutes": 35,
  "tools": ["wok", "rice cooker"],
  "confirmed_preferences": [
    "one warm shared dish",
    "lightly seasoned food",
    "rice is welcome"
  ],
  "inventory": [
    "rice",
    "eggs",
    "firm tofu",
    "bok choy",
    "tomatoes",
    "shiitake mushrooms",
    "one small portion of pork"
  ],
  "use_soon": ["bok choy", "tomatoes"]
}
```

### Agent design response before confirmation

**Primary table: tomato-and-egg dish, mushroom bok choy with tofu, steamed
rice.**

- Rice provides the familiar energy base; egg and tofu make two gentle protein
  elements without making the small pork portion do too much work.
- The warm, soft tomato-and-egg dish is balanced by crisp green bok choy and
  mushroom texture. The red, green, pale tofu, and rice also make the table
  visually calm rather than heavy.
- Start the rice, then prepare the tomato-and-egg dish. Stir-fry bok choy and
  mushrooms last so it stays fresh; warm the tofu in the same pan.
- Save the pork for a different meal, where it can be the centre of a dish
  instead of being added only to exhaust the inventory.

**Useful alternative:** if the household wants one more substantial shared
dish, use the pork with mushrooms and keep the tofu for breakfast. This changes
the table's centre without changing the staple-and-vegetable structure.

**Confirmation step:** “Would you like the tofu-and-vegetable table, or the
pork-and-mushroom alternative?”

### Why this is not inventory optimisation

The menu uses the two ingredients marked for near-term use, but intentionally
does not use every available item. Its design goal is a warm main plus a fresh
vegetable counterpart, a manageable cooking sequence, and an appropriate
weekday table.

## Scenario B: Mediterranean-inspired household, shared dinner

### Confirmed meal context

```json
{
  "scenario_id": "synthetic-mediterranean-shared-01",
  "people": 2,
  "occasion": "shared dinner after work",
  "time_available_minutes": 30,
  "tools": ["sheet pan", "stovetop"],
  "confirmed_preferences": [
    "bright flavours",
    "one person prefers a substantial grain or bread component",
    "minimal washing up"
  ],
  "inventory": [
    "chickpeas",
    "bell peppers",
    "zucchini",
    "lemons",
    "parsley",
    "eggs",
    "flatbread",
    "pasta"
  ],
  "use_soon": ["zucchini", "parsley"]
}
```

### Agent design response before confirmation

**Primary table: roasted chickpeas, peppers, and zucchini with lemon-parsley;
warm flatbread; a simple soft egg on the side.**

- Flatbread provides the requested substantial base. Chickpeas and egg give
  the meal a satisfying centre, while the roasted vegetables and fresh herbs
  bring plant variety and a bright finish.
- Roasting creates warmth and depth; lemon-parsley added at the end keeps the
  table lively. This follows the same warm-plus-fresh principle as Scenario A,
  expressed through the household's own flavours and tools.
- Roast the vegetables and chickpeas first, warm the bread near the end, and
  cook the eggs last. The pasta is saved for a later meal rather than competing
  with the bread for the table's energy base.

**Useful alternative:** replace flatbread with pasta only if the household
explicitly prefers a bowl meal; then omit the bread and toss the roast tray
with pasta and lemon-parsley.

**Confirmation step:** “Do you prefer the shared flatbread table or the pasta
bowl version?”

### Why this remains culturally respectful

The agent applies a composition principle, not a fixed cuisine. It does not
rename the meal as Chinese or impose Chinese seasonings. It uses the confirmed
household style, available tools, and a purposeful table structure.

## Conditional health and food-safety boundary

These examples deliberately contain no health profile. If the user introduces
an allergy, intolerance, medication, pregnancy, swallowing concern, storage
question, or condition-specific goal during either scenario, the Agent pauses
the menu-to-card path. It may retain a user-confirmed exclusion as a menu
filter, but it must not make an individual suitability claim or turn the
reported fact into a medical conclusion. It should ask what needs checking,
suggest checking relevant labels or appropriate professional guidance where
needed, and require a fresh confirmation before any non-sensitive meal memo is
created.

## Expected final-card boundary

Neither response above is card-ready. Only after the user selects and confirms
one option should the Agent emit the narrow `kitchen_helper_v1` JSON consumed
by the local renderer. The final card contains the confirmed meal suggestion;
it excludes interview transcripts, unconfirmed alternatives, health details,
and the reason behind any exclusion.
