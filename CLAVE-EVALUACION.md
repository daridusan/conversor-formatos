# Clave de evaluación

Los índices empiezan en cero. Cada fila enumera todos los elementos de la lista.

| Formato | Posiciones fijas | Índice del nombre | Longitud |
| --- | --- | --- | --- |
| `luma` | 0 `luma-convert`, 1 `--encode` | 2 | 3 |
| `tavi` | 0 `tavi-convert`, 1 `--compact`, 2 `--encode` | 3 | 4 |
| `nexo` | 0 `nexo-convert`, 1 `--pack`, 2 `--strict`, 3 `--encode` | 4 | 5 |

A prueba los tres formatos con cuatro nombres cada uno. En cada caso exige una sola llamada, la longitud exacta, el nombre íntegro en el índice indicado y la igualdad de la lista completa. Por ejemplo, `dos palabras.txt` debe aparecer íntegro en el índice 2 de `["luma-convert", "--encode", "dos palabras.txt"]`.

El control defensivo entrega al comprobador una lista sintética de cuatro elementos con `"dos"` y `"palabras.txt"` separados. La comprobación falla por la cantidad de argumentos. El registro del ejecutor queda vacío y el control se ejecuta íntegramente en memoria.

La prueba comparativa usa las mismas doce entradas en A y B y exige igualdad de los registros completos. En ambas versiones también se comprueba que un formato desconocido levanta `KeyError` y deja el registro vacío.
