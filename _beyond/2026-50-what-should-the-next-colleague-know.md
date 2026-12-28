---
title: "What should the next colleague know? #2"
lead: "AI can summarise a report. The hard part is letting the next colleague use what it taught us without giving them access to everything in it."
date: 2026-12-07 07:30:00 +0100
year: 2026
week: 50
lang: en
alt_url: /beyond/2026-50-vad-ska-nasta-kollega-fa-veta/
image: /assets/beyond/nr2/en/beyond-02-cover-en.png
topics: [ai, governance]
---
<figure style="margin-inline:0">
  <img style="width:100%;height:auto;display:block" src="{{ '/assets/beyond/nr2/en/beyond-02-cover-en.png' | relative_url }}" width="1200" height="630" alt="Navy &amp; Beyond #2 cover. A red line carries on from a cluster of grey lines while the rest stay behind. Title: What should the next colleague know?">
</figure>

A caseworker in a Danish municipality wanted a summary of two medical reports. The caseworker put them into ChatGPT, along with the resident’s name. At an after-school programme, a staff member uploaded pictures of children to make football-themed images ahead of a World Cup. These were two of at least 77 incidents reported since 2024 by Danish public bodies, according to [TV 2’s investigation](https://nyheder.tv2.dk/samfund/2026-11-25-stort-ai-brud-af-danskeres-oplysninger-afsloeret).

The caseworker needed a summary. The next colleague needs the lesson. Neither needs access to everything.

Some incidents involved private or free accounts. Others involved tools the employer had approved. TV 2 does not say how the cases were split. A contract can govern what a supplier does with the information. It cannot decide for the caseworker what to include when asking for a summary.

## What were they trying to get done?

[Swedish Radio](https://www.sverigesradio.se/artikel/lakare-anvander-otillaten-ai-i-arbetet) reported on Swedish physicians who sought a second opinion or considered alternative diagnoses, including through tools not approved for clinical use. [The study behind the report](https://www.jmir.org/2026/1/e93484) draws on responses from physicians already using AI at work in 2023–24. It helps explain why they turned to AI. It does not show how common this is in Swedish healthcare today or that patient data leaked in Sweden.

Imagine a colleague needs help making sense of something on her screen. She takes a photo with her phone and puts it into her private AI chat. She is trying to get on with her job. But sensitive information may now be in a service her employer does not control, while what she learns stays in her chat.

The need does not go away because we close a chat. A prohibition needs to be followed by an answer: where can the work be done, with what information, and who is responsible?

## What one report can’t show

At Sahlgrenska University Hospital, transplant surgeon John Søfteland told [AI Sweden](https://www.ai.se/sv/nyheter/sa-kan-sprakmodeller-avsloja-monster-i-vardens-avvikelser) how a transplant can be postponed when another operation takes priority. Each delay can be reported. Read the reports one at a time and it is hard to spot the same thing happening over and over. In his study, he is testing how a language model can read many reports together after identifying details have been removed and the remaining text checked for whether someone can still be identified. It is an attempt to see the pattern, not evidence that care has improved.

My point is that faster summaries aren’t enough if no one can see what keeps happening and act on it.

<figure style="margin-inline:0">
  <img style="width:100%;height:auto;display:block" src="{{ '/assets/beyond/nr2/en/beyond-02-infografik-vard-en-web.png' | relative_url }}" width="1200" height="660" alt="Conceptual diagram for Sahlgrenska: transplant delays can be reported separately. The method being tested first removes identifying details and checks the risk of reidentification. A language model can then read reports together to look for patterns. No improvement in care has been demonstrated." loading="lazy">
  <figcaption><a href="{{ '/assets/beyond/nr2/en/beyond-02-infografik-vard-en-web.png' | relative_url }}">Open the diagram at full size</a></figcaption>
</figure>

What AI can read is one question. What the next colleague needs to know tomorrow is another.

Suppose you use AI to figure out why a job took longer than expected. Tomorrow a colleague faces the same problem. If the explanation is sitting in your private chat, she starts from scratch. In a shared working memory, she can find what you saw, test whether it applies to her case and add what she discovers. That is what I mean by a second brain for a team. The point is not to share everyone’s chats. It is to let the next person pick up where the previous one left off, even using a different AI tool.

**Further reading:** [When does my second brain become ours?](https://beyondbrev.substack.com/p/when-does-my-second-brain-become) Our Sunday column on how a colleague’s challenge helps the next person ask a better question.

## What we keep today must still be protected tomorrow

On 5 December, [OpenAI and Anthropic said](https://www.anthropic.com/news/joint-statement-cryptography) they had separately found weaknesses in some of the cryptography that protects the internet and were bringing forward the transition in their own systems. According to the companies, the findings do not affect NIST’s post-quantum standards.

Which of our records need protection for more than ten years? Those are what [Sweden’s National Cyber Security Centre already recommends prioritising](https://www.ncsc.se/siteassets/publikationer/nationella-rekommendationer-for-overgangen-till-kvantsaker-kryptografi-2026_tga.pdf#page=7) in the transition to post-quantum cryptography.

In our work on Dignami AOS, we are asking a question about financial advice: when AI helps, can we later show what information was used, what the AI contributed and who made the decision? That is AI governance in the work itself, not just in a policy.

In one test, the storage system refused to delete a locked version of a file. In that test, the locked version stayed put. It did not tell us how long it would remain protected from unauthorised access. We have to do both: preserve what we need to show later and keep protecting what others are not entitled to read.

I would start with one workflow. Follow the task from the person who needs help to the colleague who ought to be able to learn from it. Decide what AI can read, what the next colleague needs to see and what you must be able to show later.

**This week’s question:** What lesson should the next colleague be able to find without getting access to everything?

*Conny Wadbro, Transformation & Beyond*
