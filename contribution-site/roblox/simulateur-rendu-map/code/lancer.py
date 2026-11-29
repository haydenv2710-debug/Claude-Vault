"""Pipeline complet : python lancer.py MaMap.rbxl [spawn|aerienne|couloir]
Lit le .rbxl, execute MapService.build() dans un Roblox emule (Lua 5.4), rend la map en PNG."""
import subprocess, sys
rbxl = sys.argv[1]; vue = sys.argv[2] if len(sys.argv) > 2 else 'spawn'
for cmd in (['parse.py', rbxl], ['export_scripts.py'], ['luau2lua.py'], ['run.py'], ['render3d.py', vue]):
    subprocess.run([sys.executable] + cmd, check=True)
