# Release policy

## Source of truth

- `main` is the canonical source branch.
- Every public release is produced from a reviewed and green commit already merged to `main`.
- Release tags and published GitHub releases are immutable.
- Release artifacts are produced from committed source, never from an uncommitted working tree.

## Version contract

- `custom_components/s8_omni/manifest.json` contains the SemVer value without a prefix, for example `1.0.0`.
- Runtime diagnostics use the matching display value, for example `v1.0.0`.
- The panel has its own coherent UI version. The first stable release aligns it to `UI v1.0.0`.
- The Git tag selected for the GitHub Release must exactly equal the manifest version, for example `1.0.0` or `1.0.9-beta007`, without a `v` prefix. The GitHub Release title is display text. HACS version selection and the release-tag validator use the tag.
- Routine beta revisions remain in Git history and `CHANGELOG.md`; they are not republished as stable releases.

## Stable release gate

Before publishing a stable release:

1. Repository checks, browser regression and official HACS validation are green.
2. The release candidate passes the physical smoke test in [`TESTING.md`](TESTING.md).
3. `README.md`, `CHANGELOG.md`, `manifest.json`, runtime constants, frontend cache keys and panel metadata describe the same release.
4. No unverified command is promoted into the public integration or panel.
5. Unknown, unavailable and stale telemetry remains explicit and fail-closed.
6. No Tuya Local Keys, cloud credentials, tokens, private identifiers, APK files without a redistributable licence, or private diagnostics are present in tracked files or release artifacts.
7. The release tag points to the exact reviewed `main` commit.

## Publication sequence

1. Freeze functional changes and create one release-only pull request.
2. Run the complete automated gate and the physical smoke checklist.
3. Merge the release pull request into `main`.
4. Record the accepted `main` commit SHA.
5. Check out that exact commit and run `python scripts/check_release_tag.py --tag 1.0.0` (substitute the intended manifest version). Stop on any failure; do not strip or add a prefix.
6. Create the immutable tag `1.0.0` on that exact commit.
7. Publish the GitHub Release `1.0.0` from the tag using the matching changelog section. Mark beta versions as pre-releases.
8. Confirm that HACS presents `1.0.0` as the remote version and that a clean install contains only `custom_components/s8_omni/` runtime files.

The `Release tag contract` workflow checks new tag pushes and published releases, and supports a manual preflight for a proposed tag on a selected source ref. Its failure reports a contract violation; it does not prevent a manual GitHub publication, so the pre-publication command above is mandatory. Regression coverage runs in required Repository checks.

The repository uses the normal GitHub source archive; `hacs.json` does not enable a separate zip release artifact.

## Post-release development

New protocol work starts from a new prerelease line. Map/Rooms, schedules, manual movement, consumable resets and other complex writes remain excluded until an outbound official-application capture and physical readback prove their exact S8 contract.

## Current published beta

The release target is [`1.0.9-beta008`](https://github.com/NikaSir/ha-s8-omni/releases/tag/1.0.9-beta008): Recorder diagnostic timestamp optimization ([PR #154](https://github.com/NikaSir/ha-s8-omni/pull/154)). Publish only after the release-only PR and the exact main commit pass the required CI gates and manifest-tag preflight. Until the GitHub Release is published, beta007 remains the published beta.

| Item | Expected value |
| --- | --- |
| HACS tag and manifest version | `1.0.9-beta008` |
| GitHub Release title | `NikaS S8 OMNI 1.0.9-beta008 / UI v1.0.14` |
| Source commit | Exact reviewed main commit identified by the immutable release tag |
| Runtime integration version | `v1.0.9-beta008` |
| Panel/diagnostics UI version | `v1.0.14` |
| Publication | Pre-release |
| Minimum Home Assistant | `2026.8.0` |

Select the complete unprefixed tag after publication. Delivery uses the standard GitHub source archive; installed acceptance and the new 24-hour Recorder comparison remain pending. See [TESTING.md](TESTING.md) and [CHANGELOG.md](../CHANGELOG.md).

## Historical published beta — 2026-11-29

The preceding HACS beta was [`1.0.9-beta007`](https://github.com/NikaSir/ha-s8-omni/releases/tag/1.0.9-beta007), published on 2026-11-29. It updates the Marketplace icon for light and dark themes ([PR #151](https://github.com/NikaSir/ha-s8-omni/pull/151)) and retains the compact connection/freshness icons aligned with NikaS v2.2 ([PR #150](https://github.com/NikaSir/ha-s8-omni/pull/150)).

| Item | Expected value |
| --- | --- |
| HACS tag and manifest version | `1.0.9-beta007` |
| GitHub Release title | `NikaS S8 OMNI 1.0.9-beta007 / UI v1.0.14` |
| Source commit | `70cebd755d62477d87cb9da1ee8ca5d5d5275179` |
| Runtime integration version | `v1.0.9-beta007` |
| Panel/diagnostics UI version | `v1.0.14` |
| Publication | Pre-release |
| Minimum Home Assistant | `2026.8.0` |

[Repository checks](https://github.com/NikaSir/ha-s8-omni/actions/runs/46301379989) and the [release-tag check](https://github.com/NikaSir/ha-s8-omni/actions/runs/46301912248) passed for the published source. Installed Home Assistant and iPhone acceptance remains pending. Follow [TESTING.md](TESTING.md).

For rollback to this preceding release, select the complete `1.0.9-beta007` tag in HACS. Delivery uses the standard GitHub source archive. See [CHANGELOG.md](../CHANGELOG.md) for previous revisions.

## Historical published beta — 2026-11-04

The beta installation target at this snapshot was [`1.0.9-beta004`](https://github.com/NikaSir/ha-s8-omni/releases/tag/1.0.9-beta004), published on 2026-09-22 as a pre-release.

| Item | Expected value |
| --- | --- |
| HACS release tag and GitHub Release title | `1.0.9-beta004` |
| Source commit | `780b108d415e08e7cbfdf698e393b9e9f41c4086` |
| Installed `manifest.json` version | `1.0.9-beta004` |
| Runtime/diagnostics integration version | `v1.0.9-beta004` |
| Panel/diagnostics UI version | `v1.0.12` |
| Minimum Home Assistant from `hacs.json` | `2026.8.0` |

The historical [`v1.0.9-beta004`](https://github.com/NikaSir/ha-s8-omni/releases/tag/v1.0.9-beta004), published on 2026-09-20, points to the same commit and retains its original tag. The prefix falls outside the current exact-match contract. Both tags install the same source.

Both labels remain public prereleases. For a test of this historical revision, record the selected tag because both aliases have the same installed manifest. GitHub's release list was observed to return the prefixed label first at this snapshot.

These tags precede PR #145: installing this beta does not install the later repository-only release-contract tooling. No historical tag needs to move.

Repository CI for the source commit passed, including HACS validation, Hassfest and browser regression. The current [acceptance checklist](TESTING.md) targets the published beta listed above.

## Historical beta delivery snapshot — 2026-09-14

- Published GitHub prerelease: [`v1.0.9-b1`](https://github.com/NikaSir/ha-s8-omni/releases/tag/v1.0.9-b1).
- Source commit: `088959f35439dcfd5ed87e62a3e878e560774329`.
- Historical exception: this tag only matches after removing its `v` prefix and does not meet the current exact-match publication contract. Preserve it unchanged as release history.
- HACS and Hassfest checks on this exact commit completed successfully.
- Delivery uses the standard GitHub source archive. `hacs.json` does not require a separately uploaded ZIP asset.
- **Target Home Assistant installation and device acceptance remain unverified.** A published beta and green CI are not evidence of a successful installed update.

## Beta acceptance in Home Assistant

1. Open this custom Integration repository in HACS and enable beta/prerelease versions in its version selection.
2. Explicitly select the [current published beta](#current-published-beta) by tag, install it after user approval, and restart Home Assistant as required.
3. Confirm the loaded integration version and panel UI version against the selected release; reopen the panel from a cold client/cache.
4. Verify the fixed header and bottom menu, device selectors, black Refresh button and completion feedback, scrolling, pinch zoom and reset. Verify telemetry updates without a full panel redraw.
5. Record the installed version, Home Assistant/HACS versions, device/client, checks performed and any errors. Do not mark acceptance complete without this evidence.
6. Publish stable only after user acceptance and version-consistent checks. Preserve existing published beta/stable tags and releases; use a new reviewed version for corrections.

This repository-specific beta policy reflects the approved publication decision and takes precedence over older blanket no-Releases wording in shared documentation. Shared pinned standards are not modified here.
