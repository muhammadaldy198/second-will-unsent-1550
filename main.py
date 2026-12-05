from pathlib import Path

# Keep the output deterministic: one poem, plain UTF-8 text, no network.
POEM = """The Second Will

I found it in her sewing box,
under the pattern for your baby blanket:
the house to you, the garden to me,
her handwriting steady as a hem.

That night I typed,
She left you the house. Come home.
Then I watched the cursor blink
until the screen went black.

You had missed the funeral for work.
I had learned the nurses' names,
washed her cups, slept in the chair,
and told myself grief had paid for the rooms.
I changed the locks before the funeral flowers died.

Every Christmas you ask
if she left a word for you.
I send snow on the roof and write,
Nothing. She was tired.

So I live in your house,
and leave every window lit.
"""

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(POEM, encoding="utf-8")
