"""
sample_inputs.py
Three test inputs for the pipeline:
  - CLEAN_INPUT_1: a normal complaint, all fields present, angry sentiment
  - CLEAN_INPUT_2: a different issue type/sentiment, to show variety
  - BROKEN_INPUT:  deliberately missing order_id, mixed language / garbled
"""

CLEAN_INPUT_1 = """\
This is James Patel. I placed an order for a coffee machine (order #74629-B) \
over two weeks ago and it has not arrived. The courier website says the \
package is still "in transit" but nothing has changed in six days. I have \
a dinner party this weekend and I specifically bought this in advance so it \
would arrive on time. This is completely unacceptable — I need someone to \
actually look into this and give me a straight answer, not an automated email.\
"""

CLEAN_INPUT_2 = """\
hi! hope you're doing well — i think there might be a small mistake on my \
bill. i signed up for the annual plan last month (order ORD-44712) but i \
was charged the monthly rate on both the 5th and the 19th instead of the \
one-time annual fee. totally fine, i know these things happen! could you \
just sort it out and refund the difference when you get a moment? really \
appreciate it, thanks!\
"""

# Deliberately broken: no order id given at all, and the message mixes in
# a chunk of garbled / non-English text plus a typo-laden, hard-to-parse
# complaint. This is the input used to demonstrate graceful degradation:
# Stage 1 should set order_id=null, add it to missing_fields, and may set
# is_garbled=true; Stage 2 should fall back to P3/general; Stage 3 should
# ask the customer for the missing order info rather than invent it.
BROKEN_INPUT = """\
omg my ordr is totaly WRONG!!! je ne comprends pas pourquoi vous envoyez \
nimporte quoi, j'ai commande un truc completement different!!! i dont have \
the order number rn i think i bought it like 10 days ago or maybe more idk. \
this is so frustrating pls just fix it asap i cant deal with this rn kdjshfk.\
"""

SAMPLE_INPUTS = {
    "Clean example 1 (missing delivery, angry)": CLEAN_INPUT_1,
    "Clean example 2 (wrong billing, casual/friendly)": CLEAN_INPUT_2,
    "Broken example (no order ID, mixed language, garbled)": BROKEN_INPUT,
}
