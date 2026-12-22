## 1.0.9-beta008 / UI v1.0.14 — 2026-12-22

- Reduce public diagnostic timestamp updates to one sample per minute during uninterrupted successful local polling (PR #154).
- Preserve the exact time internally, publish first success, failure and recovery edges immediately, and retain the actual polling interval, freshness threshold, operational entities and command readback.
- Avoid recording the duplicate connection timestamp attribute. Unit tests simulate a full day of 5-second reads; live Recorder and device acceptance remain pending. No UI change.

## 1.0.9-beta007 / UI v1.0.14 — 2026-11-29

- Update the Home Assistant Marketplace icon for light and dark themes.

## 1.0.9-beta006 / UI v1.0.14

- Link compact indicators to the NikaS UI standard and remove the unused unsupported icon.

## 1.0.9-beta005 / UI v1.0.13 — 2026-11-19

- Apply the approved NikaS variant B header: restrained title surface, complete UI / integration versions on one line, black refresh arrow on white in light mode and white arrow on a dark neutral surface in dark mode.
- Replace the large connection plaque with independent compact connection and freshness icons. Unknown and missing data remain gray; stale data use an orange clock. Expose full statuses in Diagnostics and accessible names.
- Keep the existing Header, icons, work scroll and zoom mounted during telemetry and refresh. Match the 900 ms minimum refresh feedback interval.
- Device commands and telemetry thresholds retain their existing contracts. Installed HA and iPhone acceptance remains pending.

## Repository audit maintenance — 2026-10-17

- Include the HERO regression in the required validate gate while preserving the separately required browser regression, HACS and Hassfest.
- Product/UI versions and equipment commands are unchanged; target-device acceptance remains separate.

## v1.0.9-beta004 / UI v1.0.12

- Replace all eleven S8 OMNI state scenes with one consistent 1536 × 1024 high-resolution artwork set.
- Remove the corrupted Error frame and align Base, Charging, Cleaning, Paused, Returning and station-operation compositions.
- Keep the phone scene filled while showing the complete robot and station on wider panels over a soft image-derived backdrop.
- Add asset-dimension/compression guards and browser coverage for phone/desktop image fitting.

## v1.0.8 / UI v1.0.8

- Return the panel title to `/home/overview`, independent of the entry route and saved browser state.

## v1.0.7 / UI v1.0.7

- Allow the three verified station Start commands when the local snapshot is current and the robot is factually docked, even if Tuya omits inactive DP134/135/136.
- Keep station state unknown while telemetry is absent and expose Stop only for an explicitly active operation.
- Preserve the backend DP5 dock guard and the existing post-command DP readback confirmation.

## v1.0.6 / UI v1.0.6

- Keep the connection/status indicator compact at 168–240 px on panel widths above 520 px instead of stretching it across 42% of the Overview card.
- Preserve the approved phone layout and its 44% status column unchanged.
- Add a 1024 px browser regression for the desktop indicator width.

## v1.0.5 / UI v1.0.5

- Replaces the runtime bootstrap import chain with one deterministic autonomous `s8-omni-production.js`.
- Preserves the existing cleaning presets, service settings, live preset highlighting and unknown-state button compatibility in isolated build scopes.
- Registers only the generated production bundle in Home Assistant and runs command-readback/browser regressions against that exact entrypoint.
- Adds byte-for-byte build verification; source modules remain build-time inputs and are no longer runtime dependencies.

## v1.0.4 / UI v1.0.4

- Show a green check for 1.4 seconds after a successful Home Assistant refresh request, or a red error icon after failure, then restore the refresh arrow.
- Preserve the result across live state updates and clear the previous result when a new refresh starts.
- The check confirms the HA request result; it does not independently prove fresh device telemetry.

## v1.0.3 / UI v1.0.3

- Restores the active cleaning-preset highlight when legacy selection metadata is stored under the default panel key or is missing after an upgrade.
- Infers the current preset from exact live suction/water values and gives the built-in preset priority when a user preset has identical values.
- Adds browser coverage for the retained user preset and legacy selection path. Device commands and preset values are unchanged.

## v1.0.2 / UI v1.0.2

- Isolates the Refresh busy marker from the panel-wide loading-screen class so the Header button remains a 44 × 44 px plaque while its icon spins.
- Adds a browser geometry regression for the active Refresh state. Device commands and the approved panel layout are unchanged.

## v1.0.1 / UI v1.0.1

- Preserves Refresh loading state across live header patches, with immediate busy feedback and at least 700 ms of indication, extending through the Home Assistant service response.
- Blocks repeat refresh requests during the entire indication interval and restores availability from current panel state rather than an unconditional timer.
- Adds fast, delayed and failed refresh regression scenarios. Device commands and approved layout are unchanged.

## v1.0.0 / UI v1.0.0

- Publishes the first stable S8 OMNI release from the physically accepted `1.0.0b98` command and panel baseline.
- Keeps the verified robot Start, Pause, Continue and Return-to-base sequences, confirmed station Start/Stop controls, and approved five-view panel unchanged.
- Keeps unknown and stale telemetry fail-closed, with device writes blocked when current local state cannot be confirmed.
- Adds the public Home Assistant/HACS manifest metadata, official HACS repository validation and a current release acceptance checklist.
- Retains Map/Rooms, schedules, manual movement and consumable resets as explicit future work until their exact S8 write contracts are captured and physically verified.

## v1.00_b098 / UI v0.7.45

- Moves child lock directly beside Do Not Disturb in the shared Service settings card.
- Makes child lock part of the same local draft as volume and Do Not Disturb; toggling it no longer writes immediately.
- Applies all changed Service settings through one confirmation, with the existing per-entity state readback retained for every write.
- Makes Cancel restore child lock, Do Not Disturb and volume to their current device values without sending commands.
- Updates frontend cache keys and version metadata without changing robot, station or cleaning-preset commands.

## v1.00_b097 / UI v0.7.44

- Preserves unavailable, unknown, missing, empty and malformed setting states as unknown instead of treating them as volume zero or switch off. Draft comparison uses valid typed values without truthiness or numeric coercion.
- Requires available matching Home Assistant target data with current connected telemetry for setting confirmation. A dispatched write must be followed by a change or advancing timestamp on that target; another entity's update cannot confirm it. An already satisfied valid setting needs no write.
- Keeps service drafts and the command error after a failed service call or unconfirmed response; valid zero/off readbacks still apply normally. Malformed Service readings remain unavailable for editing.
- Adds production-bootstrap command regression scenarios with synthetic HA states and time, run by repository CI. Preserves the approved cleaning presets, service layout, station controls and physical illumination behavior.
- Bumps all child-module cache keys. Hardware/Home Assistant and iPhone acceptance remain separate from these automated checks; raw protocol parsing is unchanged.

## v1.00_b096 / UI v0.7.43

- Groups child lock with volume and Do Not Disturb in the Service settings card, removing the separate Protection and Errors card.
- Keeps child lock as an immediate confirmed action with readback, independent of the volume/DND draft and Cancel/Apply.
- Moves device fault detail to Diagnostics while preserving active-fault visibility on Overview.
- Shows `Ошибок нет` only for an explicit current zero without an error state; unknown fault data says `Нет данных`, and stale data says `Данные устарели`.
- Updates frontend cache keys and version metadata without changing verified robot or station commands.

## v1.00_b095 / UI v0.7.42

- Keeps the approved two-by-three dry/wet preset layout and save-only user editors, with separate confirmed application and live readback selection.
- Compacts cleaning statistics, clarifies suction/water descriptions and removes the duplicate generic cleaning-settings entry.
- Replaces repeated station summaries with one hero containing robot/charge context; verified station Start/Stop behavior is preserved.
- Groups the three consumable rows into one card and formats exact remaining usage time in hours/minutes.
- Compacts Service volume/DND controls with explicit draft status and Cancel/Apply; child-lock confirmation/readback remains separate.
- Uses `Нет данных` for missing resource readings and positive station-data wording only for explicit complete reports; Diagnostics labels integration and UI versions separately.
- Updates all frontend child-import cache keys and version metadata without changing the verified robot command protocol or canonical NikaS shell rules.

## v1.00_b077 / UI v0.7.41

- Migrates the «Пылесос» panel to NikaS Standard v2.2, Navigation Contract v1.2 and host-bound Shell v2.1.
- Adds the capture-phase non-passive touch boundary guard so Home Assistant pull-to-refresh and outer form displacement cannot take over edge scrolling.
- Aligns the 60/64px shell rows, 52px title plaque, 26px Bottom Tab Bar icons and full «Диагностика» label.
- Adds canonical return routes for House v13 and Rooms v11 while preserving the verified S8 OMNI command protocol unchanged.

## v1.00_b076 / UI v0.7.40

- Prefixes the Home Assistant and HACS integration name with `NikaS`.
- Republishes the approved local S8 OMNI brand icon without changing panel behavior.

## v1.00_b075 / UI v0.7.40

- Rebuilt Return to base from the latest real-device trace: during active cleaning it now sends the verified Pause pair, waits for `standby`, selects `chargego`, and waits up to 30 seconds for `goto_charge` or a docked state.
- Kept idle/off-dock Return direct: no unnecessary Pause writes are sent when cleaning is not active.
- Verified both directions of all station operation flags from the official app capture: DP134/135/136 `true` starts and `false` stops dust collection, mop washing and mop drying.
- Added confirmed Start/Stop controls to the Station tab; station starts are guarded so they are available only while the robot is docked.
- Enabled the Overview red `Стоп` for each single active verified station operation.

## v1.00_b073 / UI v0.7.38

- Rebuilt Fresh Start from the official-app trace as one atomic Tuya LAN request containing `mode=smart`, `pause=false` and `power_go=true`; intermediate transport states can no longer pause the robot immediately after launch.
- Rebuilt Return to base as the single verified `mode=chargego` write. It no longer sends Pause, Stop or an additional DP1 trigger before returning.
- Restored confirmed Start and Home controls on Overview with explicit confirmation while keeping all unverified station Stop writes disabled.
- Added regression guards for the captured 2026-09-01 protocol: DP1/DP2 remain in the running state until the robot docks and changes them autonomously.

## v1.00_b072 / UI v0.7.37

- Added a bounded, secret-free protocol timeline for DP1/2/4/5/134/135/136 to both DEBUG logging and downloaded diagnostics.
- Added the read-only `Записать команды штатного приложения` button: it samples the verified control datapoints once per second for 90 seconds while the official app performs the reference sequence.
- Serialized normal polling, diagnostic capture and writes through one lock so the integration never opens overlapping LAN transactions to the vacuum.
- Disabled the disproved Start, Return and station Stop paths in the diagnostic build; the real-device-confirmed Pause command remained available.
- Recorded the 2026-09-01 baseline: the official app successfully moved from cleaning to return, docked, charged and automatically started roller cleaning, while the integration's composed return sequence did not move the robot.

## v1.00_b071 / UI v0.7.36

- Kept the real-device-confirmed Pause command unchanged.
- Resume from `paused` now clears only DP2 and no longer sends the extra DP1 transport command that made the robot pause again.
- Return to base now preserves the verified paused state, confirms `mode=chargego`, and only then sends the DP1 execution trigger.
- Added regression guards that prevent resume and return-to-base from reintroducing `pause=false`/DP1 ordering mistakes.

## v1.00_b070 / UI v0.7.35

- Removed `pause=false` and `power_go=true` from Return to base after real-device testing showed that the trigger resumes Smart cleaning even after a transient `chargego` readback.
- Return to base now writes only `mode=chargego` and succeeds only after DP5 factually reports return, charging or charged.
- Extended safe DP5 readback to 3.5 seconds; timeout fails closed without sending any cleaning continuation command.

## v1.00_b069 / UI v0.7.34

- Corrected the verified DP10 Medium water value from the assumed `normal` to the real-device diagnostic value `middle`.
- Made return-to-base fail closed: `chargego` is now read back before any trigger DP can be sent, and no cleaning trigger is written when return mode is unconfirmed.
- Skips remaining return writes when the robot already reports returning, charging or charged after the first step.
- Shows missing DP134/135/136 station telemetry consistently as `Нет данных` on Overview instead of the false `Ожидает / На связи` state.
- Added regression guards for the diagnostic findings and synchronized all integration, panel and cache-busting versions.

## v1.00_b068 / UI v0.7.33

- Rebuilt the cleaning-profile write path as one durable draft for suction, water, volume and Do Not Disturb, with a single explicit Apply action.
- Added a native confirmation summary and entity-state readback after every profile write; unconfirmed values fail closed while remaining draft changes stay available for retry.
- Prevented coordinator telemetry updates from overwriting unsaved slider and switch values, and added confirmation to Start, Return to base and child-lock changes.
- Preserved the proven station-operation emergency Stop as an immediate action without adding unsupported station-start controls.
- Made the panel host own the visual viewport, prioritized the first Overview image, aligned machine-readable version metadata and added regression checks for the complete contract.

## v1.00_b067 / UI v0.7.32

- Reworked Cleaning into compact shared two-section metric surfaces while preserving the visible `Карта и комнаты` next-stage reminder.
- Shows an active session with a zero-minute DP6 value as `< 1 мин`, stages suction/water edits until `Применить`, and keeps volume/DND on their verified entity-service paths.
- Adds the confirmed DP41 work-type readout, uses `Выкл.` for closed water, and documents that the DND period remains configured in the official application.
- Derives consumable percentages from the manufacturer life counters while retaining exact remaining minutes and warning tones; no unverified reset command is exposed.
- Preserves the stop-only DP134/135/136 station contract and replaces the obsolete station-command placeholder with a factual explanation of the unified `Стоп` action.

## v1.00_b066 / UI v0.7.31

- Requires both source-route hand-off values, rejects missing, invalid, stale and future timestamps, and consumes the pair before applying Header return-route precedence.
- Adopts NIKAS Specialized Panel UI Standard v1.9, Navigation Contract v1.1, explicit integration/registry data truth and autonomous single-entrypoint guards.
- Preserves the verified integration-owned entity-service command path; the frontend still never constructs raw Tuya DP payloads.

## v1.00_b066 / UI v0.7.30

- Rebuilt the S8 OMNI application shell against NIKAS Specialized Panel UI Standard v1.7 while preserving the verified robot and station DP semantics.
- Made the persistent Header title plaque capture and validate its source base panel once, using `return_to` / `from`, the common session hand-off, saved route, referrer, configured route and `/dashboard-actions` fallback precedence.
- Added a visible 44 px center plaque with keyboard focus and pressed states, plus the required UPS-reference shadow on both Header actions.
- Added machine-readable v1.7 navigation metadata, compliance documentation and regression guards without changing the confirmed DP134/135/136 Stop actions.

## v1.00_b065 / UI v0.7.29

- Restored the approved mobile Overview composition as four independent surfaces: state/photo, unchanged resource strip, three-section KPI strip and quick actions.
- Stabilized the two-column state header and two-line connection indicator, and reduced the iPhone Pro Max scene to 264 px so actions remain clear of the fixed Bottom Tab Bar.
- Fixed entity-registry suffix matching for `stop_dust_collection`, `stop_roller_cleaning` and `stop_roller_drying`; active station work now shows a Stop action instead of Start.
- Made station operations override simultaneous charging in the Overview KPI and replaced duplicated KPI subtext with factual context.
- Disabled robot start controls in attention/fault state, aligned workspace zoom with the 75–200% standard and made the centered Header plaque return to `/dashboard-actions`.

## v1.00_b064 / UI v0.7.28

- Fixed the live Overview state-transition layout collapse seen when the robot entered Cleaning and other non-idle states.
- Added an explicit single-column CSS Grid track to the state Hero and pinned Header, scene, resource strip and KPI strip to that column, removing the implicit-track sizing ambiguity on iOS/WebView.
- Preserved the approved v0.7.27 state images, resource strip, state-aware actions, fixed bottom navigation and stable pointwise DOM update model.

## v1.00_b063 / UI v0.7.27

- Applied the approved Overview hierarchy for base, charging, cleaning, pause, return and attention states; removed the redundant `СОСТОЯНИЕ` eyebrow and charging-complete duplication.
- Replaced the Overview telemetry-age KPI with the operational `Станция` KPI while leaving telemetry freshness in the standard connection indicator and Diagnostics.
- Added six approved state-specific local WebP scenes and preload them so live state transitions only update the existing image source without rebuilding the stable DOM shell.
- Aligned the three action buttons with the approved state semantics and kept them above the fixed Bottom Tab Bar; station maintenance operations retain their dedicated Stop action.
- Kept the three-section `Чистая вода / Грязная вода / Пыль/мешок` resource strip unchanged.

## v1.00_b062 / UI v0.7.26

- Combined battery, mode and telemetry into one three-section metric strip with a shared border, background, radius and shadow.
- Replaced the spaced uppercase metric headings with 13 px semibold title-case labels in the primary text color.
- Preserved the accepted photo height, action clearance, resource strip, fixed navigation and stable pointwise DOM updates.

## v1.00_b061 / UI v0.7.25

- Rebuilt the battery, mode and telemetry cards as an explicit two-column grid so their icons, labels and values align consistently without clipping on iPhone Pro Max widths.
- Reduced the mobile state photo from 320 px to 292 px after moving the resource strip outside it, restoring a safe visible gap between Overview actions and the fixed Bottom Tab Bar.
- Preserved the separate resource row, stable DOM shell and pointwise Home Assistant updates.

## v1.00_b060 / UI v0.7.24

- Moved the clean-water, dirty-water and dust-bag resource strip out of the product photo into its own stable Hero row.
- Used the recovered row height to close the empty space above the fixed Bottom Tab Bar without stretching the shell or moving navigation into the scroll viewport.
- Kept the image, status, resource strip, telemetry cards and actions in explicit independent rows across live state changes.

## v1.00_b059 / UI v0.7.23

- Delegated work-view controls to the permanent stable-view root, so Start, Pause, Stop, Home and station-stop actions remain bound when live state changes their button roles in place.
- Aligned the requested connection/freshness indicator with the shared LIDER-derived 16 px primary and 13 px secondary typography.
- Preserved the one-time Header, Work Viewport and Bottom Tab Bar mount; the fix does not reintroduce whole-tree rendering or alter the accepted mobile geometry.

## v1.00_b058 / UI v0.7.22

- Adopted NIKAS Specialized Panel UI Standard v1.6: each tab is mounted once and retained as a hidden/inert stable DOM view; polling never replaces the panel tree.
- Updated the connection/freshness indicator pointwise with LIDER status tint, 15 px primary text and 12 px secondary text; telemetry age cannot trigger structural rendering.
- Enforced the 12–25 px meaningful typography range and hardened two-finger double-tap reset so pinch/reset cannot open entity details or history.
- Kept Header and Bottom Tab Bar as permanent fixed shell nodes while short and long views scroll only inside the Work Viewport.
- Added an accessible label to the permanent Bottom Tab Bar without changing its geometry.
- Locked the Overview Hero into explicit status, scene and metric rows so an iOS image-source change during the docked-to-cleaning transition cannot collapse or overlap the indicator, title or telemetry cards.

## v1.00_b057 / UI v0.7.21

- Fixed the mobile panel shell to the visual viewport with `position: fixed; inset: 0`, preventing short views and outer Home Assistant scrolling from moving the Bottom Tab Bar.
- Kept Header, work viewport and Bottom Tab Bar as three isolated grid rows; only the work viewport owns vertical scrolling.
- Reduced the mobile Overview product scene from 352 px to 320 px so the full quick-action row remains above the Bottom Tab Bar without shrinking buttons or typography.

## v1.00_b056 / UI v0.7.20

- Mounted the panel shell once: Header, zoom viewport and Bottom Tab Bar now remain permanent DOM nodes across Home Assistant polling updates.
- Replaced full `shadowRoot.innerHTML` redraws with in-place synchronization of changed text nodes, classes and attributes; telemetry age is excluded from the structural key.
- Structural content changes are deferred during native scrolling and momentum, while connection/freshness categories and live values update without recreating the shell or product image.

## v1.00_b055 / UI v0.7.19

- Fixed iPhone viewport overflow by making the panel host the single dynamic-viewport height owner and clearing the legacy `min-height: 100vh` constraint.
- At exactly 100%, the work canvas now uses `transform: none`; full panel re-renders are deferred until native iOS scrolling and momentum have stopped.
- Reduced the mobile Overview scene from 376 px to 352 px so the quick actions remain above the fixed Bottom Tab Bar without reducing Header, indicator or text sizes.

## v1.00_b052 / UI v0.7.17

- Implemented NIKAS Specialized Panel UI Standard v1.5: native vertical scrolling and fixed transform origin at 100%, scale-gated axis-clamped pan above 100%, UPS Header plaques and 28 px Bottom Tab icons.
- The permanent Header left action is always the Home Assistant menu; Cleaning Settings Back moved into the work area.
- Tab and detail transitions return the work area to the top while retaining a valid saved scale.

## v1.00_b043 / UI v0.7.10

## v1.00_b049 / UI v0.7.16

- State-aware photographic Overview Hero for docked, cleaning/return, dust collection, mop washing and mop drying.
- Overview status grid removed; resources are shown as a compact strip inside the Hero.
- Added stop-only public buttons for DP134/135/136 station operations.
- Added permanent `− / % / +` workspace zoom controls while preserving pinch/pan and fixed HA shell.


- Removed the duplicate blue **Локально** badge from the product scene; the standard connection badge in the Hero header remains the single connectivity indicator.
- Finalized the approved Overview composition without changing live Home Assistant state semantics, controls, local assets or navigation.

## v1.00_b038 / UI v0.7.5

- Installed the two approved product scenes from the accepted UI renders: cleaning and docked.
- The hero selects the scene from verified dock state: cleaning/away uses the cleaning scene; charging/charged/docked/station operation uses the dock scene.
- Product art is embedded as compact verified JPEG data URIs inside the standalone frontend bundle.
- Preserved the HA menu header, live composite state, verified process legend, controls, status cards, navigation and no-synthetic-data rules.

## v1.00_b038 / UI v0.7.5

- Replaced the schematic/fallback Overview artwork with two approved product scenes taken from the accepted UI renders: cleaning and docked.
- The hero selects the scene from verified robot/dock state: cleaning/away uses the cleaning scene; charging/charged/docked/station operation uses the dock scene.
- Product art is embedded as verified JPEG data URIs inside the standalone frontend bundle, removing WebP/Canvas decoding failure modes.
- Preserved the existing HA menu header, live composite state, verified process legend, controls, status cards, navigation and no-synthetic-data rules.

## v1.00_b037 / UI v0.7.4

- Replaced the broken embedded WebP payload with a verified PNG source for reliable Canvas decoding in Home Assistant iOS WebView.
- Rebalanced the hero art/legend split so all process labels remain readable on iPhone portrait.
- Preserved Canvas rendering, verified-only process overlays, controls, and the SVG emergency fallback.

## v1.00_b036 / UI v0.7.3

- Replaced product-art `<img>` delivery with Canvas rendering via `createImageBitmap()` from the verified WebP bytes already embedded in the standalone bundle.
- This bypasses Home Assistant/iOS WebView image-source restrictions affecting both `data:` and `blob:` URLs in `<img>`.
- Added a local SVG fallback so the Overview hero can no longer become visually blank if bitmap decoding is unavailable.
- Preserved the approved product illustration, live verified overlays, legend, controls, and verified-only state semantics.

## v1.00_b035 / UI v0.7.2

- Replaced static/data-URI Overview product-art delivery with a Blob URL built from verified WebP bytes embedded in the standalone frontend bundle.
- Product artwork no longer depends on HACS copying a secondary frontend asset or on `data:` image handling in the Home Assistant iOS WebView.
- Preserved the approved product illustration, live verified overlays, process legend, controls, and verified-only state semantics.

## v1.00_b031 / UI v0.6.8

## v1.00_b034 / UI v0.7.1

- Fixed Overview product-art delivery on iOS/Home Assistant WebView by replacing the embedded data URI with a bundled static WebP asset served by Home Assistant.
- Kept the approved product-art composition and all verified live process overlays unchanged.
- Added cache busting to the product-art asset URL.

## v1.00_b033 / UI v0.7.0

- Replaced the hand-drawn Overview robot/station SVG with the approved product-art composition from the target render.
- Kept verified Home Assistant state dynamic by overlaying live wash, dust, drying and dock/charge highlights on the product illustration.
- Refined hero metrics, quick actions and status cards with lighter product-style surfaces and softer depth.
- No synthetic tank percentages and no unverified station commands were added.

## v1.00_b032 / UI v0.6.9

- Increased contrast and opacity of the Overview OMNI process legend for reliable readability on the bright hero illustration.
- Preserved verified-only process highlighting and the existing robot/station composition.

- Rebalanced Overview hero to match the approved render composition: larger robot and station, less empty space, narrower legend, deeper product materials and larger glass-like tanks.
- Verified HA state remains the only source for process highlighting; no synthetic tank levels or unverified station writes were added.

## v1.00_b030 — UI v0.6.7

- Rebuilt the Overview robot/station scene as a premium product illustration: deeper OMNI body, glass-like tanks, larger detailed robot, stronger dock geometry and cleaner live process paths.
- Preserved verified-state-only behavior; no synthetic tank percentages or unverified station commands.

# Changelog

All notable project changes are recorded here.

## [Unreleased]

### Added

- `v1.00_b029` / dashboard `v0.6.6`: refine the Overview OMNI illustration toward the approved render with a larger robot, deeper station shell, three visibly tinted modules, stronger dock geometry and softer floor/shadow depth.
- `v1.00_b029` / dashboard `v0.6.6`: keep blue/gray/orange/green process paths tied only to verified Home Assistant state while inactive modules retain a subtle presentation tint rather than looking blank.
- `v1.00_b024` / dashboard `v0.6.1`: compact the Station root view for iPhone Pro Max: replace three tall status rows with a three-column **Робот / Заряд / Операция** summary, reduce Station hero height and tighten the OMNI operation list.
- `v1.00_b024` / dashboard `v0.6.1`: define the Station acceptance target as a typical operational state that does not require vertical scrolling while preserving the fixed Bottom Tab Bar, readable operation rows and the existing active-operation indicator.
- `v1.00_b023` / dashboard `v0.6.0`: replace the root-view Back button with the native Home Assistant **Menu** action (`hass-toggle-menu`); the **Настройки уборки** drill-down keeps an explicit Back button to its parent view.
- `v1.00_b023` / dashboard `v0.6.0`: rebalance the mobile typography scale so large headings are less dominant while labels, secondary text and Bottom Tab Bar captions are easier to read on iPhone Pro Max.
- `v1.00_b022` / dashboard `v0.5.9`: add a compact daily-use state vocabulary for mobile cards: **Зарядка**, **Уборка**, **Пауза**, **Возврат**, **Сбор пыли**, **Промывка** and other short user-facing labels while raw/diagnostic values remain unchanged.
- `v1.00_b022` / dashboard `v0.5.9`: make frequent actions state-aware: while cleaning, **Пауза** becomes the primary action and **Уборка** becomes a readable running-state tile instead of looking accidentally disabled.
- `v1.00_b022` / dashboard `v0.5.9`: enlarge the active OMNI station-operation indicator and add a subtle active-row highlight so station work is visible at a glance.
- `v1.00_b021` / dashboard `v0.5.8`: restructure the root **Уборка** tab into **Текущая уборка** + two separate read-only profile cards for **Всасывание** and **Подача воды** + one **Настроить уборку** drill-down entry.
- `v1.00_b021` / dashboard `v0.5.8`: keep volume and DND as secondary context on the settings entry instead of mixing all four profile values into one dense sentence.
- `v1.00_b020` / dashboard `v0.5.7`: restore the earlier balanced card proportions as the visual reference: more generous card height/padding, larger scene, larger KPI/status typography and darker action-icon surfaces.
- `v1.00_b019` / dashboard `v0.5.6`: simplify the root **Уборка** tab into a read-only current-cleaning screen; frequent Start/Pause/Home actions remain on **Обзор** instead of being duplicated on Cleaning.
- `v1.00_b019` / dashboard `v0.5.6`: rename the root cleaning section to **Текущая уборка** and keep factual time/area metrics there.
- `v1.00_b019` / dashboard `v0.5.6`: make **Как убирать** show the live current profile — suction, water, volume and DND — and keep the whole summary as the single drill-down entry to **Настройки уборки**.
- `v1.00_b017`: decouple the native panel and entity-platform lifecycle from robot reachability during Home Assistant startup. `/dashboard-s8-omni` and the integration entities are registered before the first local Tuya I/O attempt.
- `v1.00_b017`: document the offline-safe setup contract in `docs/LIFECYCLE.md` and add CI protection against reintroducing `async_config_entry_first_refresh()` as a setup gate.
- `v1.00_b016` / dashboard `v0.5.4`: align the S8 OMNI Header and primary action row with **NikaS Integration Panel Template v1.0**: symmetric 52 px Header slots, 48 px narrow-mobile slots, icon-only Back, centered title and one Refresh action.
- `v1.00_b016` / dashboard `v0.5.4`: make the three frequent actions use equal mobile columns with vertical icon/text composition so **Уборка / Пауза / Домой** fit the iPhone Pro Max portrait viewport without horizontal clipping.
- `v1.00_b016` / dashboard `v0.5.4`: preserve Header + loading state + Bottom Tab Bar during frontend/entity-registry loading.
- `v1.00_b015` / dashboard `v0.5.3`: harden the integration-owned frontend into one autonomous production bundle: `s8-omni-panel.js`.
- `v1.00_b015` / dashboard `v0.5.3`: register the stable bundle name through `module_url` and use the dashboard version query string only for cache busting.
- `v1.00_b015` / dashboard `v0.5.3`: add CI assertions that the production panel module exists, contains no historical-version runtime imports and is the only JavaScript file shipped in the production frontend directory.
- `v1.00_b014` / dashboard `v0.5.2`: add compact **Робот** and **Станция** status cards below the frequent Overview actions so the first screen remains concise while still showing both subsystem states.
- `v1.00_b014` / dashboard `v0.5.2`: robot summary shows normalized state plus factual dock context; station summary shows normalized state plus active station operation or an explicit telemetry warning.
- `v1.00_b013` / dashboard `v0.5.1`: split the first two root tabs by responsibility: **Overview** now owns composite system state/health and frequent actions, while **Cleaning** owns the active cleaning workflow, session metrics and the entry to cleaning settings.
- `v1.00_b013` / dashboard `v0.5.1`: remove the large composite robot/station hero and station-operation block from the Cleaning tab; remove cleaning time/area/suction/water and station detail blocks from Overview.
- `v1.00_b013` / dashboard `v0.5.1`: keep the existing **Настройки уборки** drill-down as the only editable profile screen and preserve the canonical full-width fixed bottom Tab Bar.
- `v1.00_b012` / dashboard `v0.5.0`: introduce a canonical **Cleaning settings** drill-down below the root Cleaning tab.
- `v1.00_b012` / dashboard `v0.5.0`: keep the root Cleaning tab operational (state, Start/Pause/Home and cleaning metrics) while suction, water, volume and DND controls exist only on the child settings screen.
- `v1.00_b012` / dashboard `v0.5.0`: Overview **Настроить** and Cleaning **Настройки уборки** open the same child screen; child Back returns to Cleaning while the fixed bottom Tab Bar still switches root sections.
- `v1.00_b011`: add Home Assistant **Download diagnostics** support with sanitized integration/coordinator state.
- `v1.00_b011`: redact Host, Device ID and Local Key from exported diagnostics; exclude raw map/path/command/timer payloads and redact known connection identifiers from exception text.
- `v1.00_b010` / dashboard `v0.4.3`: adopt the NikaS canonical **full-width fixed bottom Tab Bar**; remove floating-card geometry from the primary section navigation.
- `v1.00_b010` / dashboard `v0.4.3`: keep the active section visually inside the shared bottom bar, preserve iOS Safe Area, and reserve enough page-bottom clearance so the last card scrolls fully above navigation.
- `v1.00_b009` / dashboard `v0.4.2`: add a public **Обновить сейчас** button entity and expose it in the unified Header.
- `v1.00_b008` / dashboard `v0.4.1`: make the five-section navigation fixed during long vertical scrolling.
- `v1.00_b007` / dashboard `v0.4.0`: adopt the explicit **← Назад** Header with parent route `/dashboard-actions` and no browser-history navigation.
- `v1.00_b006` / dashboard `v0.3.0`: add mobile segmented suction/water controls, station live-operation emphasis and cleaner daily-use copy.
- `v1.00_b004`: add the integration-owned native S8 OMNI panel at `/dashboard-s8-omni` with normalized robot/station/composite status semantics.
- `v1.00_b003`: add safe Reconfigure flow for IP address, Device ID, Local Key and Tuya protocol version.
- Standalone `s8_omni` Home Assistant integration, local Tuya LAN coordinator, config flow, vacuum controls, sensors and OMNI station telemetry.

### Fixed

- `v1.00_b024`: remove the oversized vertical whitespace from the Station summary card and shorten the overall Station screen so its primary information and operation states fit the mobile viewport more naturally.
- `v1.00_b023`: reduce the gap between display headings and small supporting copy by using a tighter 12–31 px mobile type scale instead of the previous 10/11–34+ px spread.
- `v1.00_b022`: reserve a dedicated safe text zone for station state in the Overview scene so station labels no longer overlap the OMNI illustration.
- `v1.00_b022`: prevent Russian state/value words from being split inside status and profile cards; use compact labels and safer typography instead.
- `v1.00_b022`: separate **Как убирать** information cards from the standalone **Настроить уборку** navigation card, fix the child-lock title/subtitle layout, and translate consumable `min` units to `мин` on the user-facing Service screen.
- `v1.00_b021`: the Cleaning profile summary no longer compresses suction, water, volume and DND into one primary text block; the two cleaning-critical parameters are visually independent while editing still exists only on the drill-down screen.
- `v1.00_b019`: the root Cleaning tab no longer duplicates the frequent device-action row from Overview.
- `v1.00_b017`: an offline robot at Home Assistant startup no longer prevents the config entry from loading or makes the S8 OMNI panel disappear from the sidebar. The first refresh is non-gating; failed local polling leaves the panel visible and entities unavailable/disconnected until recovery.
- `v1.00_b016`: a failed local connection can no longer leave the last robot/station DP snapshot looking like the current state. The daily UI switches to **Нет связи / Нет данных**, keeps telemetry age visible, and disables device commands until local communication is confirmed again.
- `v1.00_b016`: stale battery, mode, dock position, station operations and maintenance/control values are no longer presented as current while the local connection is disconnected or unconfirmed.
- `v1.00_b016`: reduce mobile Header/button pressure and add explicit overflow protection for Header subtitle, Hero/state text, status cards, metrics and Bottom Tab Bar labels.
- `v1.00_b015`: remove the production runtime chain `v10 → v9 → ... → v2`; panel startup no longer depends on historical frontend files or their browser-cache state.
- `v1.00_b013`: Overview and Cleaning no longer repeat the same large robot/station status and cleaning information blocks.
- `v1.00_b012`: cleaning profile controls are no longer duplicated on the root Cleaning tab.
- `v1.00_b010`: the bottom navigation no longer renders as a centered/floating rounded card; it spans the full useful viewport width with zero outer radius.
- `v1.00_b008`: bottom navigation is fixed instead of relying on sticky positioning.
- `v1.00_b006`: dashboard version labels reflect the shipped panel version and stale `mode=chargego` is not shown as an active return-to-base action after charging/charged.
- `v1.00_b004`: unknown/missing robot or station datapoints are no longer silently coerced into normal states.
- `v1.00_b002`: add the verified DP10 / `cistern` water level `closed`.

### Known limitations

- Stop command is intentionally not implemented through `v1.00_b024`.
- Consumable/map reset writes are intentionally deferred pending verification.
- DND schedule, cleaning timers and raw map/control payloads are intentionally deferred pending verification.
- Station DP134/135/136 remain read-only until station write semantics are verified end-to-end.
