# Pollard feed template (Instagram/Facebook carousels and cards, 1080x1350)

Black header with logo and blue rule at the top edge, blue footer (website, tagline, phone) at the bottom edge,
horse watermark; white teaching slides, black cover and closing slides. Matches the posts from 16 Nov 2026 on.

Slide labels (30 Nov 2026, Sarah): the label at the top of each teaching slide (e.g. "1 · Your emergency fund")
must be big and noticeable so it's read first. Use the `pill` class: solid blue tab, bold white 46px text.
Don't go back to small pale labels.

Use:
1. Fetch the fonts into ../_template-9x16/ (see its README: npm pack @fontsource/poppins @fontsource/marcellus).
2. `python3 render_feed.py spec.json outdir` (see examples/; classes: counter, swipe, pill, kicker, h1, h2, sub,
   body, small, cta, rows/row, quote, rule, qsub, attr).
3. Look at every slide before sending.

Clean look (10 Dec 2026, Sarah): no header or footer banners, no logo, website, phone number or horse watermark, and no
"Sarah Pollard · CFO..." attribution line on quote cards. The posts are already on her page. The content area is now
x 90-990, y 90-1260. Examples dated before 10 Dec were made with the old banners.

One background per post (10 Dec 2026, Sarah): use ONE theme for every slide of a post, not alternating black and white.
New theme "soft" (soft blue #E4F1F9, ink text, blue headings, darker blue #166A9B for small blue text) is the default from
10 Dec. The page counter ("1 / 4") and "Swipe" are hidden by the template: Instagram shows its own dots, so don't add them.
