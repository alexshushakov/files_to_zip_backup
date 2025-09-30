from zipfile import ZipFile
from datetime import datetime
import os
import pathlib
time_now = str(f'{datetime.now():%Y-%m-%d %H_%M_%S}')
for root,dirs,files in os.walk(os.getcwd(), topdown=False):
  for file in files:
    if pathlib.Path(file).suffix in ['.py','.ipynb']:
      with ZipFile(f'backup_{time_now}.zip','a') as zipObj:
        zipObj.write(os.path.join(root,file))
      print(file,'-','done')
