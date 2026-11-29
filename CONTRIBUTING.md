# Contributing to the GROUND Ontology Method

Thanks for considering a contribution. This project covers two different
kinds of material, and they're licensed and reviewed differently.

## What you can contribute

- **Corrections to the method** — a step description, a definition of done,
  or a role mapping in the method guide (currently the companion Medium
  article; see [README.md](README.md)) that doesn't match your own
  experience applying it.
- **Fixes to the quickstart** — a bug in
  [`example/kestrel-claims/quickstart`](example/kestrel-claims/quickstart),
  a dependency that needs bumping, or a clearer comment.
- **New worked examples** — a second end-to-end example in a different
  domain, under `example/<your-domain>/`, following the same shape as
  `kestrel-claims` (legacy schema → ontology → shapes → runnable script →
  expected output → test).
- **Templates** — reusable artifacts for a GROUND step (a competency
  question template, a rule catalogue spreadsheet, a decision register) that
  teams can copy into their own projects.

## Before you open a pull request

1. **Open an issue first** for anything beyond a typo fix or a small bug —
   it saves everyone time if the approach is agreed before the work is done.
2. **Keep examples fictional.** `kestrel-claims` is a fictional insurer. New
   examples should be fictional too — don't contribute real company data,
   real schemas from your employer, or anything you don't have the rights to
   publish under this repo's licenses (see below).
3. **Run the checks locally** before pushing:

   ```powershell
   cd example/kestrel-claims/quickstart
   pip install -r requirements.txt
   python run_ground.py
   python test_quickstart.py
   ```

   If you change `run_ground.py`, `ontology.ttl`, or `shapes.ttl`, update
   `expected_output.txt` to match and explain why the output changed in your
   PR description.
4. **For a new worked example**, include a script that produces deterministic
   output, an `expected_output.txt`, and a test that checks the two match —
   the same pattern as `test_quickstart.py`. CI should be able to run it with
   no external services or network access.
5. **For changes to the method guide**, keep the structure (purpose /
   inputs / outputs / owner / definition of done per step) so it stays a
   usable reference rather than a narrative.

## License of contributions

By submitting a pull request, you agree that:

- Code contributions are licensed under the repository's [MIT license](LICENSE).
- Contributions to the method guide, templates, or other written content are
  licensed under [CC BY 4.0](LICENSE-DOCS.md).

## Code of Conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md). Be
respectful, assume good faith, and keep disagreements focused on the work.

## Questions

Open an issue, or reach the maintainer through the contact links in the
[README](README.md#author).
