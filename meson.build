project(
  'Xfwaita',
  license: 'GPL-3',
  version: run_command('version.sh', check: true).stdout().strip()
)

source_dir = meson.project_source_root()
img2xpm = source_dir / 'img2xpm.py'

pymod = import('python')
py = pymod.find_installation('python3', required: true)

# checking for Python Imaging Library (pillow)
pillow = run_command(py, '-c', 'import PIL; print(PIL.__version__)', check: false)
if pillow.returncode() != 0
  error('Python Imaging Library (pillow) not found')
endif

# checking for imagemagick
magick = find_program('magick', required : false)
if not magick.found()
  # The convert command is deprecated in IMv7
  magick = find_program('convert', required : true)
endif

#! ----------

xfwaita_prefix = get_option('prefix')
xfwaita_datadir = join_paths(xfwaita_prefix, get_option('datadir'))

themes_dir = xfwaita_datadir / 'themes'

#! ----------

THEMERC_FILE='themerc'

# in each theme src/
PNG_TITLE_BUTTON_HOVER_ACTIVE   = 'title_button_hover_active.png'
PNG_TITLE_BUTTON_PRESSED_ACTIVE = 'title_button_pressed_active.png'

# in each theme src/
PNG_FILES_CORNER_SRC = [  # Top right corner
  'top_right_active.png',
  'top_right_inactive.png',
]

# in each theme src/
PNG_FILES_SRC = [
  'title_active.png',     # active background
  'title_inactive.png',   # inactive background
]

# in common_src/
PNG_FILES_COMMON_SRC = [
  'bottom_active.png',        # Bottom window border
  'bottom_inactive.png',
  'right_active.png',         # Right window border
  'right_inactive.png',
  'left_active.png',          # Left window border
  'left_inactive.png',
  'bottom_right_active.png',  # Bottom right window border
  'bottom_right_inactive.png',
  'bottom_left_active.png',   # Bottom left window border
  'bottom_left_inactive.png',
]

FUNCTIONS = [ 'close', 'maximize', 'minimize', 'maximize_toggled', 'menu', 'stick', 'shade' ]
PNG_FILES=[]
STATUS_PLACEHOLDER = '<status>'
foreach function : FUNCTIONS
  PNG_FILES += [
    [
      'title_' + STATUS_PLACEHOLDER + '.png',                          # example: title_inactive.png
      function + '_button_' + STATUS_PLACEHOLDER + '.png',             # example: maximize_toggled_button_inactive.png
      function.replace('_', '-') + '-' + STATUS_PLACEHOLDER  + '.png'  # example: maximize-toggled-inactive.png
    ]
  ]
endforeach

img2xpm_args = [ img2xpm, '@INPUT0@', '@OUTPUT@']

#! ----------

subdir('dark_slim')
subdir('dark_large')
subdir('light_slim')
subdir('light_large')

#! ----------

report = '\nPaths:\n'
report += '======\n'
report += '       prefix: ' + xfwaita_prefix + '\n'
report += '      datadir: ' + xfwaita_datadir + '\n'
report += '\nDependencies versions:\n'
report += '======================\n'
report += '  imagemagick: ' + magick.version() + '\n'
report += '       python: ' + py.language_version() + '\n'
report += ' PIL (pillow): ' + pillow.stdout().strip() + '\n'

message(report)
