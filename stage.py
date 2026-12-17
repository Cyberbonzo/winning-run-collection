from pathlib import Path
import shutil
root=Path(__file__).resolve().parent
stage=root/'stage'
config=['update_check = 0','fullscreen = 1','last = winrun']
for game,exe in [('winrun','wrn'),('winrungp','wrngp'),('winrun91','wrn91')]:
    dest=stage/game
    (dest/'roms').mkdir(exist_ok=True,parents=True)
    src=root/'source'/'winrun'
    shutil.copy2(src/('build-'+game)/exe,dest/exe)
    for z in [game,'namcoc65']:
        shutil.copy2(root/'private/roms'/(z+'.zip'),dest/'roms')
    shutil.copytree(stage/'fonts',dest/'fonts',dirs_exist_ok=True)
    # Do not replace an existing user's cabinet calibration.
    (dest/'extracted').mkdir(exist_ok=True)
    for chip in (src/'extracted'/game).iterdir():
        if chip.is_file() and chip.name!='nvram':
            shutil.copy2(chip,dest/'extracted')
    controls=dest/(game+'_controls.cfg')
    if not controls.exists():
        controls.write_text("""resolution = 1920x1080
window_mode = 1
widescreen = 1
wide_aspect = 16:9
wide_hud = 1
aspect = 4:3
wr_frame_rate = 2
wr_screen_filter = 0
wr_screen_shape = 0
wr_link_lights = 0
frame_rate = 60
""")
    config.append(f'program.{game} = {dest/exe}')
cfg=stage/'launcher.cfg'
if not cfg.exists():cfg.write_text('\n'.join(config)+'\n')
