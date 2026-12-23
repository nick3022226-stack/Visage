---
name: readme-feature-mockups
description: Create and add visual interaction concept mockups (especially looping GIFs) to an existing project README. Use when illustrating app or product features while distinguishing concept art from verified behavior, screenshots, recordings, or committed roadmap plans.
---

# README Feature Mockups

Create visual previews that explain an interaction while keeping the README factually clear about what is implemented, what is only a concept, and what is actually captured from the app.

## Workflow

1. **Clarify the requested scope.** Identify the target repository/README, selected features, number and format of previews, and whether “interactive” means animated illustration or a genuinely clickable demo. If the features are unspecified, ask the user to choose or authorize a small set. Do not silently invent roadmap items.
2. **Inspect before editing.** Check repository status and branch; read the relevant README section; inspect nearby assets, established visual style, and available product/app evidence. For APK-backed requests, inspect only the evidence needed to distinguish verified states or assets from absent/unverified ones. Preserve unrelated edits and functionality.
3. **Choose the right deliverable.**
   - For README-friendly visual demonstrations, make concise, silent looping GIFs (or another requested supported image format) that show a simple interaction beat: neutral/start → input or action → response → return/reset. Reuse supplied or repository imagery where appropriate and keep each requested feature distinguishable.
   - A GIF or image is **not interactive**: it cannot accept clicks, user input, camera access, or voice. If the user requires a working clickable prototype, build a separate demo using the appropriate web/app workflow; do not imply that HTML embedded in a GitHub README will execute inline. Link to a hosted demo only if requested and authorized.
4. **Keep claims accurate.** Use product evidence to classify each element as implemented and verified, illustrative, or unverified. Do not turn mockup content into a claim that a feature exists, works, or is planned. Do not label generated art as an APK screenshot or recording. For unverified interactions, use “concept,” “mockup,” or “illustrative preview” in the README and descriptive alt text. Say when simulation is visual-only (for example, no live voice recognition or camera footage). If a true APK capture is specifically requested, capture from a running app; do not substitute a mockup.
5. **Plan when useful.** For a new or ambiguous animation, provide a short storyboard (opening pose, action, response, reset, duration/loop, labels) and request review if the visual sequence materially affects the result. For clear or already-approved sequences, proceed with reasonable assumptions.
6. **Create and review assets.** Match the project’s visual language and aspect ratio; keep motion readable, loop cleanly, and avoid UI text or controls that falsely promise behavior. Inspect a representative active frame and the return-to-start frame. Correct only clear defects. Keep the asset count and resolution proportionate to README use.
7. **Integrate into the existing README.** Add previews inside the existing Features or equivalent section, with concise subheadings, one factual sentence per concept or a shared disclaimer, and descriptive alt text. Keep relative asset paths valid. Do not rewrite unrelated sections or duplicate existing feature claims.
8. **Validate.** Run `git diff --check`, the repository’s relevant documented tests, and a lightweight asset/Markdown check (format, dimensions, animation loop if GIF, paths, captions/alt text, and concept disclaimer). Review the final diff to ensure only intended files changed.
9. **Publish only when authorized.** Stage only the intended README and assets. Commit/push to the intended remote and branch only when the current request or established user instruction authorizes it. Never overwrite or bypass unrelated changes; report the commit and publication result accurately.

## README wording pattern

Adapt to the evidence and medium; do not paste boilerplate that overstates behavior.

> This looping concept mockup illustrates one possible presentation of [interaction]. It is not a screenshot or recording of the running app, and does not confirm that this exact interaction is implemented or planned.

For visual-only simulations, state the relevant boundary explicitly, e.g. “The voice cue is visual only; it does not perform speech recognition” or “The camera scene is an illustration, not live camera footage.” If the feature is verified as implemented, distinguish the verified product behavior from the mockup’s invented visual treatment.

## Completion checklist

- [ ] Requested features and deliverable type are clear.
- [ ] Every visual is distinguishable as capture, verified UI, or concept.
- [ ] Concept captions and alt text do not imply unverified functionality.
- [ ] README changes are limited to the relevant section and links resolve.
- [ ] Assets loop/render correctly and repository checks pass.
- [ ] Commit/push is performed only under authorization.
