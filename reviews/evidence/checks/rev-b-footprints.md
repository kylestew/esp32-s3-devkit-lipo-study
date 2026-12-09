# Rev B footprint verification

The saved schematic version is `237b9d9-dirty-tree-fc366e40a784`. The comparison covers S-06 and S-21 against the pinned Olimex Rev B board.

All 58 references use 20 distinct project-local footprints. The [comparison script](rev-b-footprints/verify.py) loaded each assigned library part independently, placed it at the source instance position, side and angle on a scratch board, and compared all 287 pads. The check includes numbered and mechanical pads, geometries, copper and technical layers, drills, effective mask expansion and paste margin, and pad-level clearance and zone connection overrides. It also compares printed footprint artwork, models and their transforms after removing placement-specific identifiers and normalizing numerical roundoff. All 54 referenced model instances resolve. Reference and value field placements are set during board layout.

Forty-nine assignments changed. The existing USB shell alias SH and pUEXT mounting alias MP correspond to Olimex pad 0. The two USB-C parts have the same pads but different silkscreen text positions. The two LED variants retain their original green and yellow models. Original bottom-side placements for both extension headers were replayed in the comparison.

The board-derived multipin nets agree with the saved netlist, all 71 schematic nets match the reference, and ERC returned zero violations. This footprint check does not establish enclosure clearance or independently validate models against manufactured samples. Board-level artwork, copper keepouts and routing belong to the later layout phase.

[manifest](../runs/2026-12-09-237b9d9-dirty-tree-fc366e40a784-manifest-esp32-s3-devkit-lipo-study.json) [erc](../runs/2026-12-09-237b9d9-dirty-tree-fc366e40a784-erc-esp32-s3-devkit-lipo-study.json) [netlist](../runs/2026-12-09-237b9d9-dirty-tree-fc366e40a784-netlist-esp32-s3-devkit-lipo-study.xml) [footprints](../runs/2026-12-09-237b9d9-dirty-tree-fc366e40a784-footprints.txt)
