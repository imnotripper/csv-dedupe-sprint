# Candidates considered

1. Parse fields with a CSV parser, dedupe on joined fields.
   Rejected: slower, and quoted commas invite edge bugs.
2. Hash each line with a custom hash table.
   Rejected: Set already does this, faster and shorter.
3. Sort lines, drop adjacent duplicates, restore order by index.
   Rejected: O(n log n) plus index bookkeeping.
4. Whole-line Set, single pass, header seeded outside the set.
   Chosen: fastest simple design, first occurrence and order
   preserved by construction, fits the character gate easily.

Winner: candidate 4, implemented in main.py.
