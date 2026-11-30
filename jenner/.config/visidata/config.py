# VisiData configuration — ~/.config/visidata/config.py

options.disp_menu = False

#disable alt h which triggers menus, need alt h to move to netrw
BaseSheet.unbindkey('Alt+h')

#remove message of the day
options.motd_url = ''

#inc default col width to reduce text truncation
options.default_width = 80

#hide status messages (this is fixed in newer release)
options.disp_sidebar_width = 1
options.disp_sidebar_height = 1

#use terminal colours
options.color_default = ''
options.color_status = 'bold'
options.color_active_status = 'bold'
options.color_inactive_status = ''
options.color_keystrokes = 'bold'
options.color_longname = 'bold'

#vim-like: move to first and last variables
TableSheet.bindkey('0', 'go-leftmost')
TableSheet.bindkey('$', 'go-rightmost')
