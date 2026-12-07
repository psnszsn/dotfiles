config.load_autoconfig()

c.tabs.position = 'left'
c.auto_save.session = True
# Colemak-DH home row, strongest fingers first.
c.hints.chars = 'tnseriaogm'
# Two-finger horizontal swipe goes back/forward in history. Needs a restart.
c.qt.args = ['enable-features=TouchpadOverscrollHistoryNavigation,OverscrollHistoryNavigation']

# Colemak mnei motions, mirroring nvim/lua/my/keymaps.lua: m/n/e/i take over
# h/j/k/l, and the displaced keys move onto the freed ones (h=n, k=m, l=i).
# Uppercase follows the same permutation.
normal = {
    'm': 'scroll left',
    'n': 'scroll down',
    'e': 'scroll up',
    'i': 'scroll right',
    'M': 'back',
    'N': 'tab-next',
    'E': 'tab-prev',
    'I': 'forward',
    'gN': 'tab-move +',
    'gE': 'tab-move -',
    'h': 'search-next',
    'H': 'search-prev',
    'k': 'quickmark-save',
    'K': 'bookmark-add',
    'l': 'mode-enter insert',
}

caret = {
    'm': 'move-to-prev-char',
    'n': 'move-to-next-line',
    'e': 'move-to-prev-line',
    'i': 'move-to-next-char',
    'M': 'scroll left',
    'N': 'scroll down',
    'E': 'scroll up',
    'I': 'scroll right',
    'j': 'move-to-end-of-word',
}

# Old homes that end up with nothing to do.
unbound = {
    'normal': ['j', 'J', 'L', 'gJ', 'gK'],
    'caret': ['h', 'k', 'l', 'H', 'J', 'K', 'L'],
}

for mode, keys in unbound.items():
    for key in keys:
        config.unbind(key, mode=mode)

for mode, bindings in (('normal', normal), ('caret', caret)):
    for key, command in bindings.items():
        config.bind(key, command, mode=mode)

# Ctrl-n / Ctrl-p walk down / up the completion and prompt lists; Ctrl-d /
# Ctrl-u page through the completion list.
config.bind('<Ctrl-N>', 'completion-item-focus next', mode='command')
config.bind('<Ctrl-P>', 'completion-item-focus prev', mode='command')
config.bind('<Ctrl-D>', 'completion-item-focus next-page', mode='command')
config.bind('<Ctrl-U>', 'completion-item-focus prev-page', mode='command')
config.bind('<Ctrl-N>', 'prompt-item-focus next', mode='prompt')
config.bind('<Ctrl-P>', 'prompt-item-focus prev', mode='prompt')
