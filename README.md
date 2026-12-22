# AISquare-Studio/.github

The public profile of the [AISquare-Studio](https://github.com/AISquare-Studio) organization on GitHub.

- `profile/README.md` is the page visitors see at [github.com/AISquare-Studio](https://github.com/AISquare-Studio).
- `profile/assets/` holds the animated hero (one SVG for the light theme and one for the dark theme) and four product screens copied from [aisquare.studio](https://aisquare.studio), with sample data.
- `.github/scripts/gen_trace.py` generates both SVGs. To change their words, edit the script and run `python3 .github/scripts/gen_trace.py profile/assets`. The `Check profile assets` workflow fails a pull request if the SVGs no longer match the script.

Pull requests need one approval from a code owner in `.github/CODEOWNERS`.
