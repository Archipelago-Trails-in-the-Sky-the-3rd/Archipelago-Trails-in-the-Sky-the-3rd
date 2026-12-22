from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld


class TitsThe3rdWeb(WebWorld):
    """Web integration for Trails in the Sky the 3rd"""

    theme = "ocean"
    bug_report_page = "https://github.com/Archipelago-Trails-in-the-Sky-the-3rd/Archipelago-Trails-in-the-Sky-the-3rd/issues/new?assignees=&labels=bug&template=bug_report.yaml&title=%5BBug%5D%3A+Brief+Description+of+bug+here"

    setup = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Archipelago for Trails in the Sky 3rd",
        "English",
        "setup_en.md",
        "tits_the_3rd/en",
        ["tdolkins", "hell259"],
    )

    tutorials = [setup]
