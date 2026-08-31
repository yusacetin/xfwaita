project(
  'Xfwaita',
  license: 'GPL-3',
  version: run_command('version.sh', check: true).stdout().strip()
)

source_dir = meson.project_source_root()
img2xpm = source_dir / 'img2xpm.py'

custom_install = source_dir / 'custom_install.py'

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

configs = [
  { # Xfwaita-dark-slim theme
                'theme_mode': 'dark',
             'theme_section': 'slim',
            'HMAR_BUTTON_FG': 11,
            'VMAR_BUTTON_FG': 14,
   'VMAR_BUTTON_FG_INACTIVE': 15,
            'HMAR_BUTTON_BG': 0,
            'VMAR_BUTTON_BG': 5,
      'HMAR_MENU_LEFT_SHIFT': 1,
  },
  { # Xfwaita-dark-large theme
                'theme_mode': 'dark',
             'theme_section': 'large',
            'HMAR_BUTTON_FG': 12,
            'VMAR_BUTTON_FG': 19,
   'VMAR_BUTTON_FG_INACTIVE': 20,
            'HMAR_BUTTON_BG': 0,
            'VMAR_BUTTON_BG': 7,
      'HMAR_MENU_LEFT_SHIFT': 1,
  },
  { # Xfwaita-light-slim theme
                'theme_mode': 'light',
             'theme_section': 'slim',
            'HMAR_BUTTON_FG': 11,
            'VMAR_BUTTON_FG': 15,
   'VMAR_BUTTON_FG_INACTIVE': 15,
            'HMAR_BUTTON_BG': 0,
            'VMAR_BUTTON_BG': 4,
      'HMAR_MENU_LEFT_SHIFT': 1,
  },
  { # Xfwaita-light-large theme
                'theme_mode': 'light',
             'theme_section': 'large',
            'HMAR_BUTTON_FG': 12,
            'VMAR_BUTTON_FG': 20,
   'VMAR_BUTTON_FG_INACTIVE': 20,
            'HMAR_BUTTON_BG': 0,
            'VMAR_BUTTON_BG': 7,
      'HMAR_MENU_LEFT_SHIFT': 1,
  },
]

# --
# --
# --

# array that will contain all generated XPM files
# that will be installed by our custom install script
xpm_files_to_install = []

foreach config : configs
       theme_mode = config['theme_mode']
    theme_section = config['theme_section']
    theme_src_dir = theme_mode + '_' + theme_section / 'src'
   common_src_dir = 'common_src' / theme_mode
       theme_name = theme_mode + '-' + theme_section
  theme_full_name = meson.project_name() + '-' + theme_name
theme_install_dir = themes_dir / theme_full_name / 'xfwm4'
      install_tag = theme_full_name + '-theme'
themerc_file_path = theme_src_dir / THEMERC_FILE

  png_hover_input_file_path = theme_src_dir / PNG_TITLE_BUTTON_HOVER_ACTIVE
png_pressed_input_file_path = theme_src_dir / PNG_TITLE_BUTTON_PRESSED_ACTIVE

         HMAR_BUTTON_FG = config['HMAR_BUTTON_FG']
         VMAR_BUTTON_FG = config['VMAR_BUTTON_FG']
VMAR_BUTTON_FG_INACTIVE = config['VMAR_BUTTON_FG_INACTIVE']
         HMAR_BUTTON_BG = config['HMAR_BUTTON_BG']
         VMAR_BUTTON_BG = config['VMAR_BUTTON_BG']
   HMAR_MENU_LEFT_SHIFT = config['HMAR_MENU_LEFT_SHIFT']

  foreach png_input_file_name : PNG_FILES
    foreach status : [ 'active', 'inactive' ]
            png_status_title_name = png_input_file_name[0].replace(STATUS_PLACEHOLDER, status)
      png_status_func_button_name = png_input_file_name[1].replace(STATUS_PLACEHOLDER, status)
             png_status_file_name = png_input_file_name[2].replace(STATUS_PLACEHOLDER, status)

      input_file_1_path = theme_src_dir / png_status_title_name
      input_file_2_path = common_src_dir / png_status_func_button_name

      # -- hover / pressed icons (only when status == 'active')
      if( status == 'active' )
        png_hover_icon_name = png_input_file_name[2].replace('<status>', 'prelight')
        png_hover_file_path = meson.current_build_dir() / png_hover_icon_name

       png_pressed_icon_name = png_input_file_name[2].replace('<status>', 'pressed')
        png_pressed_file_path = meson.current_build_dir() / png_pressed_icon_name
      endif

      # defining horizontal foreground margin
      HMAR_FG = HMAR_BUTTON_FG
      if( png_status_file_name.substring(0, 4) == 'menu' )
        # additional left shift for menus icons
        HMAR_FG = HMAR_FG - HMAR_MENU_LEFT_SHIFT
      endif

      # defining vertical margin depending on active/inactive status
      VMAR_BUTTON = VMAR_BUTTON_FG
      if( status == 'inactive' )
        VMAR_BUTTON = VMAR_BUTTON_FG_INACTIVE
      endif

      # defining foreground geometry with margins
      geometry_fg = '+' + HMAR_FG.to_string() + '+' + VMAR_BUTTON.to_string()
      # defining background geometry with margins
      geometry_bg = '+' + HMAR_BUTTON_BG.to_string() + '+' + VMAR_BUTTON_BG.to_string()

      if(magick.version().version_compare('< 7'))
        # old « convert » command bahavior is different depending on parameters...
        magick_args = [
          '-page', '+0+0', '@INPUT0@',
          '-page', geometry_fg, '@INPUT1@',
          '-background', 'none', '-layers', 'merge', '+repage',
          '@OUTPUT@'
        ]

        # -- hover / pressed icons (only when status == 'active')
        if( status == 'active' )
          magick_special_args = [
            '-page', '+0+0', '@INPUT0@',
            '-page', geometry_bg, '@INPUT2@', # hover/pressed input file path
            '-page', geometry_fg, '@INPUT1@',
            '-background', 'none', '-layers', 'merge', '+repage',
            '@OUTPUT@'
          ]
        endif
      else
        # ... compared to new « magick » (>= 7) command
        magick_args = [
          '-gravity', 'NorthWest',
          '@INPUT0@', '-geometry', '+0+0',
          '@INPUT1@', '-geometry', geometry_fg,
          '-background', 'none',
          '-composite',
          '@OUTPUT@'
        ]

        # -- hover / pressed icons (only when status == 'active')
        if( status == 'active' )
          magick_special_args = [
            '-gravity', 'NorthWest',
            '@INPUT0@', '-geometry', '+0+0',
            '@INPUT2@', '-geometry', geometry_bg,  # hover/pressed input file path
            '-composite',
            '@INPUT1@', '-geometry', geometry_fg,
            '-background', 'none',
            '-composite',
            '@OUTPUT@'
          ]
        endif
      endif

      # custom target to run imagemagick to create active/inactive PNG
      png = custom_target(
        'generate-' + theme_full_name + '-' +  png_status_file_name, # must be unique
        input : [ files(input_file_1_path), files(input_file_2_path) ],
        output : theme_full_name + '-' + png_status_file_name,
        command : [magick] + magick_args,
        install : false,
      )

      # replace file extension for XPM output file
      xpm_file_name = png_status_file_name.replace('png', 'xpm')
      # exception for minimize -> hide
      if( xpm_file_name.substring(0, 8) == 'minimize' )
        xpm_file_name = xpm_file_name.replace('minimize', 'hide')
      endif

      # run img2xpm python script to create and install XPM
      xpm = custom_target(
        'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
        input : png,
        output : theme_full_name + '-' + xpm_file_name,
        command : [py] + img2xpm_args,
        install : false,
      )

      xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]

      # -- hover / pressed icons (only when status == 'active')
      if( status == 'active' )
        # imagemagick -> hover PNG
        png = custom_target(
          'generate-' + theme_full_name + '-' + png_hover_icon_name, # must be unique
          input : [
            files(input_file_1_path),
            files(input_file_2_path),
            files(png_hover_input_file_path)
          ],
          output : theme_full_name + '-' + png_hover_icon_name,
          command : [magick] + magick_special_args,
          install : false,
        )

        # replace file extension for XPM output file
        xpm_file_name = png_hover_icon_name.replace('png', 'xpm')
        # exception for minimize -> hide
        if( xpm_file_name.substring(0, 8) == 'minimize' )
          xpm_file_name = xpm_file_name.replace('minimize', 'hide')
        endif

        # img2xpm -> hover XPM
        custom_target(
          'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
          input : png,
          output : theme_full_name + '-' + xpm_file_name,
          command : [py] + img2xpm_args,
          install : false,
        )

        xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]

        # imagemagick -> pressed PNG
        png = custom_target(
          'generate-' + theme_full_name + '-' + png_pressed_icon_name, # must be unique
         input : [
            files(input_file_1_path),
            files(input_file_2_path),
            files(png_pressed_input_file_path)
          ],
          output :  theme_full_name + '-' + png_pressed_icon_name,
          command : [magick] + magick_special_args,
          install : false,
        )

        # replace file extension for XPM output file
        xpm_file_name = png_pressed_icon_name.replace('png', 'xpm')
        # exception for minimize -> hide
        if( xpm_file_name.substring(0, 8) == 'minimize' )
         xpm_file_name = xpm_file_name.replace('minimize', 'hide')
        endif

        # img2xpm -> pressed XPM
        xpm = custom_target(
          'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
          input : png,
          output : theme_full_name + '-' + xpm_file_name,
          command : [py] + img2xpm_args,
          install : false,
        )

        xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]
      endif # if( status == 'active' )
    endforeach # foreach status : [ 'active', 'inactive' ]
  endforeach # foreach png_input_file_name : PNG_FILES

  # -- create left and right top corners PNG and XPM
  foreach png_input_file_name : PNG_FILES_CORNER_SRC
    input_file_1_path = theme_src_dir / png_input_file_name
    png_status_file_name = png_input_file_name.replace('_', '-')

    # replace file extension for XPM output file
    xpm_file_name = png_status_file_name.replace('png', 'xpm')

    # img2xpm -> top-right corner XPM
    xpm = custom_target(
      'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
      input : [ files(input_file_1_path) ],
      output : theme_full_name + '-' + xpm_file_name,
      command : [py] + img2xpm_args,
      install : false,
    )

    xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]

    png_status_file_name = png_status_file_name.replace('right', 'left')

    # « magick (>=7) » and « convert (<7) » arguments are the same
    magick_args = [
      '-define', 'png:color-type=6',
      '@INPUT0@',
      '-flop',
      '@OUTPUT@'
    ]

    # imagemagick -> top-left corner PNG
    png = custom_target(
      'generate-' + theme_full_name + '-' + png_status_file_name, # must be unique
      input : [ files(input_file_1_path) ],
      output : theme_full_name + '-' + png_status_file_name,
      command : [magick] + magick_args,
      install : false,
    )

    # replace file extension for XPM output file
    xpm_file_name = png_status_file_name.replace('png', 'xpm')

    # img2xpm -> top-left corner XPM
    xpm = custom_target(
      'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
      input : png,
      output : theme_full_name + '-' + xpm_file_name,
      command : [py] + img2xpm_args,
      install : false,
    )

    xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]

  endforeach
  # --

  foreach png_input_file_name : PNG_FILES_SRC
    input_file_1_path = theme_src_dir / png_input_file_name

    # replace file extension for XPM output file
    xpm_file_name = png_input_file_name.replace('_', '-').replace('png', 'xpm')

    foreach num : [ '1', '2', '3', '4', '5' ]
      new_xpm_file_name = xpm_file_name.replace('-', '-' + num + '-')

      # img2xpm -> XPM
      xpm = custom_target(
        'generate-' + theme_full_name + '-' + new_xpm_file_name, # must be unique
        input : [ files(input_file_1_path) ],
        output : theme_full_name + '-' + new_xpm_file_name,
        command : [py] + img2xpm_args,
        install : false,
      )
      xpm_files_to_install += [ [ xpm, new_xpm_file_name, install_tag ] ]
    endforeach
  endforeach

  foreach png_input_file_name : PNG_FILES_COMMON_SRC
    input_file_1_path = common_src_dir / png_input_file_name

    # replace file extension for XPM output file
    xpm_file_name = png_input_file_name.replace('_', '-').replace('png', 'xpm')

    # img2xpm -> XPM
    xpm = custom_target(
      'generate-' + theme_full_name + '-' + xpm_file_name, # must be unique
      input : [ files(input_file_1_path) ],
      output : theme_full_name + '-' + xpm_file_name,
      command : [py] + img2xpm_args,
      install : false,
    )
    xpm_files_to_install += [ [ xpm, xpm_file_name, install_tag ] ]
  endforeach

  # install themerc file
  install_data(
    themerc_file_path,
    install_dir: theme_install_dir,
    install_tag: install_tag
  )

  # rename and install all generated XPM files using our custom script
  # Meson cannot rename file if installed directly with custom_target()
  # and « output: » parameter of custom_target() must always be unique
  foreach xpm : xpm_files_to_install
    meson.add_install_script(
      [py] + [ custom_install ],
      xpm[0],
      theme_install_dir,
      xpm[1],
      install_tag : xpm[2]
    )
  endforeach

endforeach # foreach config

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
