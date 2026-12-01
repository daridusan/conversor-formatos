# Conversor simulado

El conversor recibe un formato, un nombre y un ejecutor inyectado. Las pruebas usan un ejecutor que guarda cada lista recibida y devuelve un texto fijo. El formato desconocido produce `KeyError`.

Desde esta carpeta, en PowerShell, con Python 3 y Git disponibles, ejecutá estos comandos. Usá nombres de carpeta libres para `a` y `b`.

```powershell
python -B -m unittest -v base.test_converter
Copy-Item -Recurse base a
git apply --directory=a diff-a.patch
python -B -m unittest -v a.test_converter
Copy-Item -Recurse a b
git apply --directory=b diff-b.patch
python -B -m unittest -v b.test_converter test_comparison
```

El parche A agrega las pruebas de argumentos y el control defensivo. El parche B se aplica sobre A y extrae la construcción de argumentos a `arguments.py`. La prueba comparativa importa ambas versiones y ejecuta las mismas entradas en memoria.
