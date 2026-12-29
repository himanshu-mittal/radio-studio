# Radio Studio • Hindi business Shorts release standard

Define success before writing. One viewer can name a specific business decision, tell you why it changed and try it elsewhere. The story is interesting before any advice. One memorable visual proves the change. Use the criteria below for the final film, independently of the earlier 8/10 development rubrics. This is an editorial target. Never manufacture a listener score or promise views.

## Before directing
Write the shopkeeper's desire and the cost of getting it wrong. Save the question, first guess, setback, new evidence, reversal and payoff in order. Read the ending against the first line. Cut advice the story already explains. For this series try beginning with a customer request or refusal. Compare it with the best numbers-first alternative. Do not force every episode into the same shape.

For each beat record what the viewer expects before and after, the visible cause of change, who speaks, an intention and one change in pace or pitch. Example from the flower shop — an order sounds welcome, a refusal surprises us, ten slips explain it, one destination changes the cost, a question about colours signals acceptance. The customer supplies the missing fact. The narrator does not announce the lesson in advance.

## Eight tests
Score 0 for missing, wrong or confusing, 1 for understandable with a repair needed, 2 for clear on one play with timestamped evidence. For a finished recommendation require 2 on every test. Missing evidence means unreviewed. These are separate judgements.
* opening — by five seconds an unfamiliar viewer can name what they want to know. Do not count a vague teaser.
* setback — the viewer can identify a concrete downside and the moment the character reacts to it.
* turn — a newly observed fact changes the choice. The later decision would make less sense without it.
* payoff — close the opening loop with an action or line before the takeaway. Test transfer to another shop.
* performance — eyes, hands, expression and pauses serve the changing emotional state. Watch muted and describe the decision. Reject an accidental half-face, duplicate, identical blink timing or impossible grip.
* continuity — inspect the first, middle and last frame of each shot, rapid movement and both sides of cuts at phone size. Preserve actor identity, object ownership, eyelines and screen geography. Check all four edges. Background detail should support the story.
* sound — listen without pictures. A Hindi listener can distinguish the disappointment, interruption and relief, repeat the amounts and hear every final syllable. Compare at equal loudness. A mechanical verdict triggers another take. Pitch range or speed alone earns no points.
* facts — check the spoken script against on-screen labels and subtitles. Reconcile units and costs, separate remaining contribution from net profit, label fiction and disclose synthetic speech in upload copy.

## Hard checks
Run quality.py movie.mp4 frames.jsonl review.json from this skill. One JSON object per frame in presentation order with frame (zero based), shot, cast (array of actors containing id, design and head), and caption if present. Use pixel bounds [left,top,right,bottom] from final transforms at 1080×1920, including zoom. Provide conservative bounds for hair and hats. Log only visible actors. For intentionally crowded shots stage anonymous silhouettes separately and check edges manually. No blanket exemptions. Bounds are estimates. Metadata cannot detect an extra baked-in face, an occluded prop or an incorrect renderer log. Inspect the decoded pixels too.

Exit 1 means technical repair, 2 means editorial review is pending, 0 means checks recorded. No exit code authorizes publishing. Start with evals/review-template.json. Bind the review to the final movie hash. A new cut invalidates the old review. For each score provide the observation and time in evidence. Verify actual speech independently, including names, numbers, units and last words. Confirm rights and the channel owner's preference from real evidence. Use evals/judge.md to compare styles without claiming an independent verdict from the creator. Store private channel metrics outside the plugin. Compare like-for-like 24 hour and seven day windows.

## Performance pass in 1.4

Run performance.py before quality.py. Read references/performance.md. Review one timed example each of action, reaction, contact with an object and vocal recovery. Retain an unprompted account of the numbers heard. Compare with the script only after listening. A transcript match is a text check. A model critique is a separate observation. Record a requested self-review honestly and keep human approvals blank unless supplied. Deliver a prepared upload kit when requested, with a separate publication decision.
