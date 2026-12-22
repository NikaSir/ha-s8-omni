# S8 OMNI current beta acceptance

This checklist targets the HACS beta release target `1.0.9-beta008`, runtime integration `v1.0.9-beta008` and panel `UI v1.0.14`. Select the unprefixed tag listed in the [release policy](RELEASES.md#current-published-beta). Physical acceptance of this beta remains pending.

Before device-side testing, back up Home Assistant. Keep the existing approved local integration configuration; do not enable a duplicate S8 OMNI integration. Device commands or deliberate connectivity interruptions require separate approval. The passive Recorder check does not require either.

## Automated gate

The pull request must pass the `Repository checks` workflow. GitHub requires `validate` and `browser-regression` for merging:

- `validate` aggregates repository checks, HACS validation, Hassfest and the HERO surface check.
- `browser-regression` exercises the production bundle, command/readback behavior and Header in Chromium.

Automated browser fixtures do not replace physical robot, Home Assistant registry, iOS safe-area, touch-gesture or installed-cache acceptance.

## Historical stable baseline (not current beta acceptance)

These pre-existing baseline results are retained as history. Re-run the unchecked checklist below for the current beta; do not treat these checkmarks as proof of its installation or iPhone acceptance.

- [x] Integration installs through HACS and creates one S8 OMNI device.
- [x] Local polling returns robot, station, battery, cleaning and consumable telemetry.
- [x] Start, Pause, Continue and Return to base have been captured and physically confirmed.
- [x] Dust collection, mop washing and mop drying have verified Start and Stop directions.
- [x] Volume, Do Not Disturb and child lock use public Home Assistant entities with confirmed readback.
- [x] The five-view panel renders on iPhone Pro Max portrait and follows NikaS Specialized Panel UI Standard v2.2.
- [x] Diagnostics export redacts Host, Device ID and Local Key and excludes raw map/path/command/timer payloads.
- [x] Unknown or stale local telemetry is never presented as a current normal state.

## Final physical smoke test

Record HA Core, HACS, iOS, Safari/Companion versions, connection route, date and selected HACS tag. Installation, restart and device commands require user approval. Run this sequence after installing the release candidate and restarting Home Assistant:

- [ ] HACS selected tag and installed manifest version are both `1.0.9-beta008`.
- [ ] Panel Diagnostics shows integration `v1.0.9-beta008` and UI `v1.0.14`, matching downloaded integration diagnostics.

1. **At the dock**
   - [ ] Overview shows a green filled connection cloud and a green circled freshness check. Diagnostics says `Локально` and `Данные актуальны`.
   - [ ] Robot state, charge and station idle state match the official application.
   - [ ] Refresh shows immediate busy feedback, completes, and changes no control DP.

2. **Start, Pause and Continue**
   - [ ] `Уборка` starts Smart cleaning and reaches factual cleaning state.
   - [ ] `Пауза` reaches factual paused state.
   - [ ] `Уборка` from paused continues the same job and does not pause again.

3. **Return to base**
   - [ ] `Домой` during cleaning first reaches the verified paused/standby transition and then factual return state.
   - [ ] The robot docks and charging/station telemetry appears without a manual integration reload.

4. **Station operations while docked**
   - [ ] Dust collection starts and stops.
   - [ ] Mop washing starts and stops.
   - [ ] Mop drying starts and stops.
   - [ ] An active operation exposes the unified immediate `Стоп` on Overview.
   - [ ] Station Start remains unavailable while the robot is away from the dock.

5. **Service settings**
   - [ ] Volume, Do Not Disturb and child lock can be changed together and applied with one confirmation.
   - [ ] Each changed value clears from the draft only after matching entity-state readback.
   - [ ] `Отменить` discards the complete local draft without sending a service call.
   - [ ] A failed or unconfirmed write leaves the draft available for retry and shows a visible error.

6. **Connection loss and recovery**
   - [ ] After a failed local poll the connection cloud is orange and crossed out; absent/unconfirmed connection uses a gray question cloud. Preserved stale telemetry uses an orange clock, missing telemetry a gray question clock. Previous telemetry is not shown as current.
   - [ ] Start, Pause, Home, station operations and editable settings are disabled while current truth is unavailable.
   - [ ] The panel remains registered and usable after a Home Assistant restart while the robot is offline.
   - [ ] Restoring the robot returns live data and controls automatically without reloading the config entry.

7. **Installed frontend**
   - [ ] A cold local-LAN load and a cold Home Assistant Cloud/Nabu Casa load show `UI v1.0.14`.
   - [ ] Header shows both complete versions `UI v1.0.14 / 1.0.9-beta008` on one line, including at 320px. Verify black refresh on white in light mode and white on a dark neutral surface in dark mode. Fixed Bottom Tab Bar, long vertical scroll, iOS safe areas, pinch/pan and two-finger reset remain correct.
   - [ ] The Marketplace icon is legible in light and dark themes.
   - [ ] No `Unable to load custom panel`, `Configuration error`, white remount flash or historical panel-module request appears.
   - [ ] The Header title opens `/home/overview`, independent of the entry route and saved browser history.
   - [ ] All eleven `hero-*.webp` assets load/decode without 404; observed robot/station scenes match actual states. Do not induce a device fault just to test the Error artwork.
   - [ ] Telemetry refresh preserves the current tab, scroll and zoom without reloading the panel bundle; verify last-successful-update time against the configured polling interval.
   - [ ] Repeat in Safari and Companion on iPhone, portrait/landscape, LAN and Nabu Casa. At 100%, scroll only the workspace and reveal its last card above the bottom menu/safe area.
   - [ ] Pinch/pan affects only the workspace (75–200%); 97–103% snaps to 100%; stationary two-finger double-tap resets scale and position.

## Diagnostics and privacy

Download diagnostics from **Settings → Devices & services → S8 OMNI** and verify:

- [ ] integration version is `v1.0.9-beta008` and dashboard version is `v1.0.14`;
- [ ] Host/IP, Device ID and Local Key are redacted;
- [ ] raw map, path, command, timer and account payloads are absent;
- [ ] normalized robot/station/composite state and known safe scalar datapoints remain available.

## Pending Recorder diagnostic optimization acceptance

- [ ] With the default 5-second polling interval, observe exact response times in downloaded integration diagnostics and unchanged instantaneous telemetry age/status.
- [ ] During a healthy quiet hour, the two public diagnostic timestamps change approximately once per minute, without interrupting updates to operational entities. Check full (not significant-only) history for both entities.
- [ ] On an approved connection-loss/recovery test, verify immediate health changes and that the timestamp sensor retains the actual last successful response during failure, then publishes the first recovered response immediately. No new timestamp may be invented on failure.
- [ ] Compare equal 24-hour Recorder windows before and after deployment; count state rows separately for the connection and timestamp entities, retain outage transitions, and identify concurrent Recorder changes. No device action or database purge is needed for the passive count.

## Current deliberate limits

- General `vacuum.stop` is not exposed; Pause and the verified station-operation Stop controls remain separate.
- Map/Rooms, DND schedule, cleaning timers, manual-direction control and consumable resets remain unavailable.
- No complex/raw DP write may enter production from APK research alone. It requires a controlled outbound capture on this S8 OMNI and physical state confirmation.

Stop testing additional writes if any command behaves unexpectedly. Preserve secret-free Home Assistant logs and diagnostics before changing the protocol implementation.
