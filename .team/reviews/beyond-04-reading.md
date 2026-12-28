verdict: approve

Judge review of PR #147, head 43f559d70928dad61006b486e14c29ca87524146, read-only, no tools run in this session.

**Scope match.** The diff touches exactly two files, one paragraph each: `_beyond/2026-52-vem-hinner-ingripa.md` and `_beyond/2026-52-who-gets-to-change-the-decision.md`. Each change prepends the approved sentence to the existing Nadella paragraph. Both strings match the approved wording character for character, including the curly apostrophes in the English sentence. The remainder of each paragraph, the LinkedIn link target, headings and every other file are unchanged. No price, booking, contact, footer, CNAME, config or founder claim is touched, so no Human-merge path applies.

**Evidence accepted.**
- The HTML check and both archive tests passed, Swedish and English, mobile and desktop.
- The Playwright renders at both widths list the expected posts in both archives with no errors.
- The Jekyll comparison shows rendered HTML identical to master once the inserted sentence is removed. That confirms there is no other rendered change.

**Not checked, stated plainly.**
- I did not run any check myself. This verdict rests on the attached evidence and the diff text.
- External links: OECD and Taylor & Francis return 403, the LinkedIn post returns 999. These are pre-existing network limitations and the targets are unchanged by this PR. They are listed as not checked, not as passed.
- The dates in the new sentences rest on the human's approval of the exact wording. 20 December 2026 is a Sunday, consistent with the Monday 21 December commit. I could not open the Anthropic report to confirm the 15 December date.

**Nit, not blocking.** The English paragraph now mixes a curly apostrophe in the new sentence with straight apostrophes in the existing text. This follows the approved wording and can be harmonised later if wanted.

**Authorization.** The operator may record this as the Judge's approving review and route approval for head 43f559d only, together with this review record and nothing else, once pr-check is green on that head, Codex has finished on it with no P0/P1 or M/S open, and the branch still contains master. Any new commit on the branch voids this verdict and needs a fresh Judge review.

Judge, Claude Fable 5.1, on behalf of Conny Wadbro

Release evidence: [clean Codex review](https://github.com/conwad-lab/tb-site/pull/147#issuecomment-7904229046). Clarification for the link check above: the 999 was for the LinkedIn profile. The Nadella post returned 200. No link changed.
