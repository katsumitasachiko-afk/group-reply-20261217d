# RESEARCH — group-reply-20261217d

Slug: u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26
Status: competition already open, free entry. Builder session: GLM first per user order of 16 Dec.

## 1. Requirements and gate

- The program writes ONE group-chat reply message — a single message, never a thread — whose job is to end a heated group chat in one reply.
- Gate: 25 words maximum. Target length is 0.75x to 0.98x of the gate, stated here as the working band: 0.75 x 25 = 18.75 and 0.98 x 25 = 24.5, so the entry must land at 19-24 words inclusive.
- Character band, stated: 100-160 characters. The chosen entry is counted by hand and re-counted with wc BEFORE main.py is written, and it must sit inside both bands or it gets reworked.
- Hard content rules from the brief: at most 2 anchor numbers; no name+money cost; no ledger arithmetic; a visible chat-native action everyone recognises; deadpan register; punchline lands immediately; no mock-official voice; the final clause carries a concrete consequence driven by a concrete number (a time marker alone does not count as the working number).
- Delivery: main.py is stdlib-only and fully deterministic, writes entry.txt (utf-8) into MAKEFUN_OUTPUT_DIR or /output, creates the directory when missing, and asserts the length against the 25-word gate before writing. Two runs must produce byte-identical files (hash equality checked).

## 2. Field, blind ranking, saturation

- Field size: 4908 entries. Ranking is produced blind: judges see titles only, contents are withheld from the judges and from us. Honest status: the rank of this entry is unknown and cannot be checked from the workdir; nothing here claims a rank, a placement, or a result, and no online verification was performed because the brief forbids browsing, fetching, and searching.
- Saturation counts already visible across the field (how many entries lean on each token): reply 437, next 233, ruling 181, hosts 129, adjourned 124, court 107, grandma 89, whoever 81, official 76, screenshot 67, mom 66, christmas 60, types 51, motion 47, snacks 44.
- Saturation check, written out: the chosen entry is scanned token by token against the avoided clusters. Forbidden and confirmed absent from the final text: ruling, court, adjourned, motion (courtroom cluster); hosts; grandma; mom; screenshot; next (next-typist cluster); whoever; official; types and typing; christmas; snacks; and the word reply itself, which 437 entries already burn. Final text under consideration: "I muted this chat days ago. There are 500 unread messages, and every one of you lost an argument to Do Not Disturb." None of the forbidden tokens appear; the text survives the check.
- Winner pattern inferred from the judge brief only (no field peeking, no browsing): a chat-native visible action everyone recognises (pinning, renaming the chat, a poll, muting, a shared note or fridge list); one or two concrete numbers where the number drives a consequence in the final clause; deadpan delivery; the punchline arriving with no wind-up; and no mock-official voice. The brief's ordering (funnier, then relatable, then original) implies early blind rounds are decided by humor first and universal recognisability second, with originality as the late tie-decider, so the entry leads with a joke grounded in the most widely shared group-chat behaviour available: silencing the room and letting the settings do the winning.

## 3. Rules honored

- Force_Last: the forced last message is the entry. The writer emits exactly one message and stops; nothing trails it, and the program's final output is the reply text alone.
- Quota: one entry per repo and builder; a single message, no sequences, no alternates shipped alongside.
- Blind rounds: judging is pairwise and blind; titles only; contents withheld. No contact with judges and no metadata that leaks identity.
- Swiss + playoff: the field runs Swiss pairing rounds, then top performers advance to a playoff bracket. The entry must survive repeated pairings, so it avoids niche in-jokes that only land once and leans on behaviour every participant has done.
- Tie: ties break to smaller text — the shorter entry wins when otherwise equal. The target band (19-24 words) keeps deliberate headroom below the 25-word gate instead of stuffing it, which also helps if a tie ever reaches the smaller-text rule.

## 4. Judge criteria, quoted in order

The brief states, verbatim and in order: "Judge pairwise: 1 funnier; 2 more relatable; 3 more original." So the ranking keys are: first funnier, second more relatable, third more original. Candidates below are scored against keys 1 and 2 first, exactly as the ordering demands; key 3 is recorded but never allowed to override keys 1-2.

## 5. Candidates, scoring, editorial risk, choice

Candidate A — mute verdict:
"I muted this chat days ago. There are 500 unread messages, and every one of you lost an argument to Do Not Disturb."
- 23 words, 115 chars (hand count; re-verified with wc before main.py was written).
- Key 1 funnier: 5/5. The mute feature is personified as an undefeated opponent and the loss is announced deadpan, like breaking news about a fight that ended days before anyone noticed.
- Key 2 relatable: 5/5. Muting mid-fight is the single most universal group-chat move, and the unread pile is the badge everyone has watched climb while pretending not to look.
- Key 3 original: 4/5. Mute jokes exist; naming Do Not Disturb as the actual winner of the argument is the fresh part.
- Editorial risk: "days ago" is loose timing and could be pinned to a weekday — kept, because announcing an old mute as a verdict IS the deadpan joke. Second risk: "argument" is a generic noun — kept, it is the shared object every chat recognises. No veto triggered.

Candidate B — rigged poll:
"Made a poll: 'who won.' The only option was 'nobody,' and it won 24 to 0. Poll closed. You're welcome."
- 20 words. Key 1: 4/5 (a rigged ballot is amusing), key 2: 4/5 (who-won standoffs are common), key 3: 3/5 (poll gags are a known shape).
- Editorial risk: 24 and 0 are two anchor numbers plus a score line that brushes ledger arithmetic, and "You're welcome" can tip from deadpan to smug — REVISE required if chosen. Scores below A on key 1, so not chosen.

Candidate C — shared list:
"I added 'apologize' to the shared shopping list between 'milk' and 'bread.' It's been there 3 weeks; the milk got bought twice."
- 22 words. Key 1: 3/5 (a quiet smile, not a laugh), key 2: 4/5 (household lists are familiar), key 3: 4.5/5 (least-used angle of the four).
- Editorial risk: "3 weeks" is a time marker, so the working number rests on "twice," which is borderline against the checklist; the domestic scale reads couple-fight more than group chat — REVISE required if chosen. Weakest on key 1, so not chosen.

Candidate D — rename:
"Renamed the chat 'No Winner.' It now tells the truth over all 9 names, 24/7, and nobody has to concede a single point."
- 23 words. Key 1: 3/5, key 2: 4/5, key 3: 3.5/5.
- Editorial risk: 24/7 next to 9 names reads gimmicky, and "tells the truth" leans abstract where the brief wants concrete — REVISE required if chosen. Not chosen.

Choice: Candidate A. Reason: it wins the two keys that decide early blind rounds — funnier first, relatable second — with exactly one working anchor number (500 unread) driving the final-clause consequence, one visible chat-native action (muting), an immediate punchline, zero saturated tokens, and no ledger arithmetic. It was not chosen for being shortest (B is shorter) or sweetest (C is sweeter); it was chosen on criterion fit.

3-word angle: Do Not Disturb
Criterion 1: 1 funnier -> every one of you lost an argument to Do Not Disturb
Criterion 2: 2 more relatable -> I muted this chat days ago
