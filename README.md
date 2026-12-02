# GitHub Achievement Guide

A small guide to GitHub profile achievements and the activities that can help earn them. GitHub awards achievements automatically; requirements and availability can change, and awards may not appear immediately.

## Achievements to work toward

| Achievement | How to work toward it | What you need |
| --- | --- | --- |
| Pull Shark | Author pull requests that are merged. Community guides report two merged PRs for the first badge. | Contributions that can be merged, here or in other repositories. |
| YOLO | Merge a pull request you authored without a review. | A repository where review is not required. Do not bypass another project's review rules. |
| Quickdraw | Close an issue or pull request shortly after opening it; community guides report a five-minute window. | An issue or PR you can close. |
| Pair Extraordinaire | Collaborate on a change and include a real co-author in a commit on a merged PR. | Another contributor and an email address associated with their GitHub account. |
| Starstruck | Build and share a useful public repository that other people choose to star. | Stars from other users. |
| Galaxy Brain | Provide helpful answers in GitHub Discussions that are marked as answers. | A repository with Discussions enabled and people who can mark answers. |
| Public Sponsor | Sponsor an eligible person or project publicly through GitHub Sponsors. | GitHub Sponsors availability and a sponsorship. |

Historical or event-specific badges may no longer be obtainable. Do not buy stars, impersonate co-authors, or bypass project rules to pursue achievements.

## Check your progress

1. Open your GitHub profile and look for **Achievements**. Check your profile settings if achievements are hidden.
2. Search your merged PRs at `https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AYOUR_USERNAME`, replacing `YOUR_USERNAME` with your login.
3. Allow time for GitHub to update your profile. Counts and community-reported thresholds are not a guarantee that a badge will be awarded.


## Estimate Pull Shark progress

Install [GitHub CLI](https://cli.github.com/) and authenticate with `gh auth login`. With Python 3 installed, run:

```sh
python3 scripts/pull_shark_progress.py              # authenticated user
python3 scripts/pull_shark_progress.py YOUR_USERNAME # another user
python3 -m unittest discover -s tests                # run tests
```

The tool counts merged PRs visible to the authenticated account using GitHub search and estimates the next tier from community-reported thresholds. Search can be incomplete, private contributions may not be visible, and GitHub may count eligibility differently. It does not award badges.

## Contributing

Useful corrections and links to current GitHub documentation are welcome. Open an issue or a pull request describing the change and its source.

## References

- [GitHub Docs: Customizing your profile](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/customizing-your-profile)
- [Community achievement reference](https://github.com/Thinkright20/Profile-Badges)
