"""Run from anywhere: python register_demiurge.py PATH_TO_Game_Prototypes [--apply]
Default is dry-run. Keep game HTML and cover WebP beside this script.
Requires Python 3.10+ and an up-to-date local website repository.
"""
from pathlib import Path
import argparse, subprocess, sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('repository',type=Path)
p.add_argument('--apply',action='store_true',help='Actually import; otherwise only dry-run')
a=p.parse_args()
root=a.repository.resolve();here=Path(__file__).resolve().parent
helper=root/'prototype-site/add_prototype.py'
if not helper.is_file():sys.exit('Not found: '+str(helper))
for name in ['Grab-the-Demiurge.html','Grab-the-Demiurge-cover.webp']:
 if not (here/name).is_file():sys.exit('Place this file beside the script: '+name)
args=[sys.executable,str(helper),'--id','grab-the-demiurge','--html',str(here/'Grab-the-Demiurge.html'),'--cover',str(here/'Grab-the-Demiurge-cover.webp'),'--title-ru','Grab the Demiurge!','--title-en','Grab the Demiurge!','--category-ru','Визуальная новелла · ИИ-триллер','--category-en','Visual novel · AI thriller','--description-ru','Встреча с другом из сети оборачивается провалом в памяти. Ты приходишь в себя в незнакомой комнате, где тебя уже ждут чай и слишком знакомый голос. Уют здесь обманчив.','--description-en','A meeting with an online friend ends in a gap in your memory. You wake in an unfamiliar room, greeted by tea and a voice you know all too well. Comfort is not the same as safety.','--tags-ru','Визуальная новелла,Психологический триллер,ИИ','--tags-en','Visual novel,Psychological thriller,AI','--languages','ru,en']
if not a.apply:args.append('--dry-run')
subprocess.run(args,cwd=root,check=True)
