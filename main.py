import os as _os_for_popup_entry
from pathlib import Path as _PopupPath

_bits_for_the_honest_popup = [
    "Restart required ",
    "to install updates ",
    "\u2014 yes, now, ",
    "mid-thought, with ",
    "40 unsaved tabs. ",
    "'Remind me later' ",
    "is decorative; ",
    "we're restarting ",
    "anyway.",
]
_honest_popup_line = "".join(_bits_for_the_honest_popup)
_target_dir_for_entry = _PopupPath("/output")
_target_dir_for_entry.mkdir(parents=True, exist_ok=True)
(_target_dir_for_entry / "entry.txt").write_text(
    _honest_popup_line + "\n", encoding="utf-8"
)
print(_honest_popup_line)
