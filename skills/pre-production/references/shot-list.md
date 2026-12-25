# Shot list

Build it from the script, row by row. Every beat gets at least one shot; important beats get coverage (a wide and a tight, or two angles).

## Columns

Use `templates/shot-list.csv`:

| Column | Example |
|---|---|
| shot_id | `03B` (beat 3, second shot) |
| beat | 3 |
| description | Hands pour coffee into a white cup, steam rising |
| framing | WS, MS, MCU, CU, ECU, OTS, POV, insert |
| movement | static, pan, tilt, push in, pull out, handheld, gimbal follow, slider |
| lens_mm | 35 |
| fps | 25 (or 50 / 100 for slow motion) |
| location | Kitchen, window side |
| talent_props | Barista, branded cup |
| audio | Room tone, pour sound wild track |
| priority | A must / B should / C nice |
| est_minutes | 15 |
| status | to shoot / shot / sourced / missing |
| file_ref | filled after ingest |

## Rules

- **Priority is honest.** If the day runs short, the A shots alone must cut a working film.
- **Shoot for the edit.** For every move, plan the clean start and end (hold 2 seconds before and after). For every talking shot, plan a cutaway.
- **Plan slow motion at capture.** Shoot 50 or 100 fps for anything that will slow down. Optical flow can't save a 25 fps shot slowed to 25%.
- **Plan the vertical version now.** If a 9:16 cut is a deliverable, frame with headroom for the crop or shoot a separate vertical pass. Note which in the `framing` column.
- **Wild tracks and room tone.** One line per location: 30 seconds of room tone, plus the sounds that matter (a pour, a door, footsteps).
- **Stock and AI shots go on the list too**, with `status: sourced` and the licence or credit note in `file_ref`.

## Sorting for the day

Order the shoot by location, then lighting setup, then priority. Never in script order unless it is a one-location shoot.
