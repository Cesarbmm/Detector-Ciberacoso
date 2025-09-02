pyinstaller --onefile --windowed \
--icon="estilos/icon.ico" \
--add-data="estilos/Logo.png:estilos" \
--add-data="patrones/patrones.json:patrones" \
--add-data="algoritmos/kmp.py:algoritmos" \
--add-data="algoritmos/boyer_moore.py:algoritmos" \
--add-data="estilos/styles.py:estilos" \
--add-data="estilos/Logo2.png:estilos" \
--add-data="ia/AnalizadorIA.py:ia" \
--add-data="mensajes:mensajes" \
--add-data="resultados:resultados" \
--hidden-import=transformers.pipelines \
--hidden-import=transformers.models.bert \
--hidden-import=transformers.models.auto \
--hidden-import=transformers.configuration_utils \
--hidden-import=transformers.tokenization_utils \
--hidden-import=transformers.tokenization_utils_base \
--hidden-import=transformers.file_utils \
--hidden-import=transformers.modeling_utils \
--additional-hooks-dir=. \
--distpath="/c/Users/pc/Desktop" \
--noconfirm \
--clean \
--name "DetectorCiberacoso" \
Detector_EDA.py



pyinstaller --onefile --windowed \
--icon="estilos/icon.ico" \
--add-data="estilos/Logo.png;estilos" \
--add-data="patrones/patrones.json;patrones" \
--add-data="algoritmos/kmp.py;algoritmos" \
--add-data="algoritmos/boyer_moore.py;algoritmos" \
--add-data="estilos/styles.py;estilos" \
--add-data="estilos/Logo2.png;estilos" \
--add-data="ia/AnalizadorIA.py;ia" \
--add-data="mensajes;mensajes" \
--add-data="resultados;resultados" \
--distpath="C:\Users\pc\Desktop" \
--noconfirm \
--clean \
--name "DetectorCiberacoso" \
Detector_EDA.py


pyinstaller --onedir --windowed \
--icon="estilos/icon.ico" \
--add-data="estilos/Logo.png;estilos" \
--add-data="patrones/patrones.json;patrones" \
--add-data="algoritmos/kmp.py;algoritmos" \
--add-data="algoritmos/boyer_moore.py;algoritmos" \
--add-data="estilos/styles.py;estilos" \
--add-data="estilos/Logo2.png;estilos" \
--add-data="ia/AnalizadorIA.py;ia" \
--add-data="mensajes;mensajes" \
--add-data="resultados;resultados" \
--hidden-import=transformers \
--hidden-import=torch \
--hidden-import=tkinter \
--hidden-import=PIL \
--exclude-module=torch.distributed \
--exclude-module=torch.utils.tensorboard \
--distpath="C:\Users\pc\Desktop" \
--noconfirm \
--clean \
--name "DetectorCiberacoso" \
Detector_EDA.py


pyinstaller --onedir --windowed \
--icon="estilos/icon.ico" \
--add-data="estilos/Logo.png;estilos" \
--add-data="patrones/patrones.json;patrones" \
--add-data="algoritmos/kmp.py;algoritmos" \
--add-data="algoritmos/boyer_moore.py;algoritmos" \
--add-data="estilos/styles.py;estilos" \
--add-data="estilos/Logo2.png;estilos" \
--add-data="ia/AnalizadorIA.py;ia" \
--add-data="mensajes;mensajes" \
--add-data="resultados;resultados" \
--hidden-import=transformers \
--hidden-import=torch \
--hidden-import=torch.distributed \
--hidden-import=torch.distributed.rpc \
--hidden-import=torch._C \
--hidden-import=torch._VF \
--hidden-import=torch.nn \
--hidden-import=tkinter \
--hidden-import=PIL \
--collect-all torch.distributed \
--exclude-module=torch.utils.tensorboard \
--distpath="C:\Users\pc\Desktop" \
--noconfirm \
--clean \
--name "DetectorCiberacoso" \
Detector_EDA.py