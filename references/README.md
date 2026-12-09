# Olimex Rev B reference
The local hardware files come from [Olimex commit 98e62ae2](https://github.com/OLIMEX/ESP32-S3-DevKit-LiPo/tree/98e62ae2b9b1e52448ec585089730defb45ba869). Preserve these originals for comparison.
- [Published schematic PDF](olimex/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B.pdf)
- [Legacy KiCad schematic](olimex/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B.sch) and [published netlist](olimex/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B.net)
- [Bill of materials](olimex/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B-BOM.pdf)
- [Routed PCB](olimex/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B.kicad_pcb)
- [Olimex attribution and hardware licence](olimex/README.md#licenses)

Espressif describes the GPIO0 pull-up and the GPIO46 condition for entering download mode in its [ESP32-S3 boot mode guide](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html). This applies to the U4 manual boot controls.

The [Nexperia BC817 series datasheet](https://assets.nexperia.com/documents/data-sheet/BC817_SER.pdf), table 3, confirms base, emitter and collector pin numbering for T1 and T2.

For U3, section 5.3 of the [WCH CH340 datasheet](https://datasheet.lcsc.com/datasheet/pdf/e2f14e51aaa60c793f1f0cbc8a5d5faa.pdf#page=6) explains the 4.7 kΩ link between CH340X pins 5 and 6 for push-pull DTR mode.

For FET1, see the [Will Semiconductor WPM2015 datasheet](https://xonstorage.z8.web.core.windows.net/pdf/willsemiconductor_wpm20153tr_apr22_xonlink.pdf). The package pin numbers are gate 1, source 2 and drain 3.

For U2, the [Silergy SY8089/SY8089A application note](https://www.olimex.com/Products/Components/IC/SY8009A/resources/SY8089AAAC.pdf) identifies the SY8089AAAC variant and its regulator pinout.
