#! Xfwaita-light-large theme
#
    theme_mode = 'light'
 theme_section = 'large'
 theme_src_dir = 'src'
common_src_dir = '../common_src/' + theme_mode
    theme_name = theme_mode + '-' + theme_section

theme_full_name = meson.project_name() + '-' + theme_name
theme_install_dir = themes_dir / theme_full_name / 'xfwm4'

install_tag = theme_full_name + '-theme'

themerc_file_path = theme_src_dir / THEMERC_FILE

  png_hover_input_file_path = theme_src_dir / PNG_TITLE_BUTTON_HOVER_ACTIVE
png_pressed_input_file_path = theme_src_dir / PNG_TITLE_BUTTON_PRESSED_ACTIVE

# Margin variables
HMAR_BUTTON_FG = 12
VMAR_BUTTON_FG = 20
VMAR_BUTTON_FG_INACTIVE = 20

HMAR_BUTTON_BG = 0
VMAR_BUTTON_BG = 7

HMAR_MENU_LEFT_SHIFT = 1 # additional left shift for menus icons

# --
# --
# --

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
      'generate-' + png_status_file_name, # must be unique
      input : [ files(input_file_1_path), files(input_file_2_path) ],
      output : png_status_file_name,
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
    custom_target(
      'generate-' + xpm_file_name, # must be unique
      input : png,
      output : xpm_file_name,
      command : [py] + img2xpm_args,
      install : true,
      install_dir: theme_install_dir,
      install_tag: install_tag
    )

    # -- hover / pressed icons (only when status == 'active')
    if( status == 'active' )
      # imagemagick -> hover PNG
      png = custom_target(
        'generate-' + png_hover_icon_name, # must be unique
        input : [
          files(input_file_1_path),
          files(input_file_2_path),
          files(png_hover_input_file_path)
        ],
        output : png_hover_icon_name,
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
        'generate-' + xpm_file_name, # must be unique
        input : png,
        output : xpm_file_name,
        command : [py] + img2xpm_args,
        install : true,
        install_dir: theme_install_dir,
        install_tag: install_tag
      )

      # imagemagick -> pressed PNG
      png = custom_target(
        'generate-' + png_pressed_icon_name, # must be unique
        input : [
          files(input_file_1_path),
          files(input_file_2_path),
          files(png_pressed_input_file_path)
        ],
        output : png_pressed_icon_name,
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
      custom_target(
        'generate-' + xpm_file_name, # must be unique
        input : png,
        output : xpm_file_name,
        command : [py] + img2xpm_args,
        install : true,
        install_dir: theme_install_dir,
        install_tag: install_tag
      )
    endif # if( status == 'active' )
  endforeach # foreach status : [ 'active', 'inactive' ]
endforeach # foreach png_input_file_name : PNG_FILES

#
# -- create left and right top corners PNG and XPM
foreach png_input_file_name : PNG_FILES_CORNER_SRC
  input_file_1_path = theme_src_dir / png_input_file_name
  png_status_file_name = png_input_file_name.replace('_', '-')

  # replace file extension for XPM output file
  xpm_file_name = png_status_file_name.replace('png', 'xpm')

  # img2xpm -> top-right corner XPM
  custom_target(
    'generate-' + xpm_file_name, # must be unique
    input : [ files(input_file_1_path) ],
    output : xpm_file_name,
    command : [py] + img2xpm_args,
    install : true,
    install_dir: theme_install_dir,
    install_tag: install_tag
  )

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
    'generate-' + png_status_file_name, # must be unique
    input : [ files(input_file_1_path) ],
    output : png_status_file_name,
    command : [magick] + magick_args,
    install : false,
  )

  # replace file extension for XPM output file
  xpm_file_name = png_status_file_name.replace('png', 'xpm')

  # img2xpm -> top-left corner XPM
  custom_target(
    'generate-' + xpm_file_name, # must be unique
    input : png,
    output : xpm_file_name,
    command : [py] + img2xpm_args,
    install : true,
    install_dir: theme_install_dir,
    install_tag: install_tag
  )
endforeach
# --

foreach png_input_file_name : PNG_FILES_SRC
  input_file_1_path = theme_src_dir / png_input_file_name

  # replace file extension for XPM output file
  xpm_file_name = png_input_file_name.replace('_', '-').replace('png', 'xpm')

  foreach num : [ '1', '2', '3', '4', '5' ]
    new_xpm_file_name = xpm_file_name.replace('-', '-' + num + '-')

    # img2xpm -> XPM
    custom_target(
      'generate-' + new_xpm_file_name, # must be unique
      input : [ files(input_file_1_path) ],
      output : new_xpm_file_name,
      command : [py] + img2xpm_args,
      install : true,
      install_dir: theme_install_dir,
      install_tag: install_tag
    )
  endforeach
endforeach

foreach png_input_file_name : PNG_FILES_COMMON_SRC
  input_file_1_path = common_src_dir / png_input_file_name

  # replace file extension for XPM output file
  xpm_file_name = png_input_file_name.replace('_', '-').replace('png', 'xpm')

  # img2xpm -> XPM
  custom_target(
    'generate-' + xpm_file_name, # must be unique
    input : [ files(input_file_1_path) ],
    output : xpm_file_name,
    command : [py] + img2xpm_args,
    install : true,
    install_dir: theme_install_dir,
    install_tag: install_tag
  )
endforeach

# install themerc file
install_data(
  themerc_file_path,
  install_dir: theme_install_dir,
  install_tag: install_tag
)
