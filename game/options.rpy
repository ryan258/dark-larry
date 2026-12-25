## Minimal Ren'Py 8.x configuration for Dark Larry ("Lounge Prototype")

define config.name = _("Dark Larry: Lounge Prototype")
define config.version = "2.0.0"
define build.name = "DarkLarry"
define config.save_directory = "DarkLarry-V1"

define config.screen_width = 1280
define config.screen_height = 720
define config.window = "auto"

## Save slot pictures (the fallback size is only 66 x 50)
define config.thumbnail_width = 256
define config.thumbnail_height = 144

define config.has_sound = False
define config.has_music = False
define config.has_voice = False

define config.default_fullscreen = False

default preferences.text_cps = 45
