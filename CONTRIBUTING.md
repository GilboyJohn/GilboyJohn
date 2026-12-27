# Suggesting a profile correction

For software changes, follow the linked project's own contribution guide. Use this repository for the profile page itself.

1. Look for a related issue or pull request. Share one correction at a time with the relevant paragraph, public link and expected destination.
2. For links to a project or pull request, check that someone signed out of GitHub can open them. Distinguish submitted work from merged or released work. Keep private projects and third-party information out of the profile.
3. Use only approved captures from the public project. Check that the caption matches the visible feature, the alt text describes its purpose and the link opens the right repository. Check the rendered layout at phone and desktop widths.
4. Run `python check_profile.py` with Python 3 from this folder. It checks Markdown link labels and GitHub project and pull request links. Check HTML links and image URLs separately. An API limit is an incomplete result.
5. Summarize the correction, evidence, results and any gaps. Review the final diff and take responsibility for all contributions, including any AI-assisted work, before requesting review.
