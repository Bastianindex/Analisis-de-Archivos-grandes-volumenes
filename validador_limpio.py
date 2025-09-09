import re
from datetime import datetime

# =============================
# Función auxiliar para validar fechas
# =============================
def validar_fecha_formato(fecha_str, nombre_campo):
    """
    Valida que una fecha tenga el formato DD/MM/YYYY HH:MI:SS
    Retorna None si es válida, mensaje de error si es inválida
    """
    if not fecha_str.strip():
        return None  # Campo vacío es válido
    
    patron_fecha_hora = r"^\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2}$"
    if not re.match(patron_fecha_hora, fecha_str.strip()):
        return f"{nombre_campo} inválido: '{fecha_str}' (formato debe ser DD/MM/YYYY HH:MI:SS)"
    return None

# =============================
# Función de validación de una línea
# =============================
def validar_registro(linea):
    campos = linea.strip().split(';')
    errores = []

    # Extender con vacíos para evitar errores de índice si faltan campos
    while len(campos) < 27:
        campos.append('')

    # Campo 0: operación, varchar2(25)
    if len(campos) > 0 and len(campos[0]) > 25:
        errores.append("Campo 0 (operación): longitud inválida, máximo 25")

    # Campo 1: grupo, varchar2(1)
    if len(campos) > 1:
        grupo = campos[1].strip()
        if len(grupo) != 1:
            errores.append("Campo 1 (Grupo): debe tener 1 carácter")
        elif grupo not in ("1", "5", "6"):
            errores.append(f"Campo 1 (Grupo): valor inesperado '{grupo}'")

    # Campo 2: familia ICS, varchar2(20)
    if len(campos) > 2 and len(campos[2]) > 20:
        errores.append("Campo 2 (familia ICS): longitud inválida, máximo 20")

    # Campo 3: rut cliente, varchar2(25)
    if len(campos) > 3 and len(campos[3]) > 25:
        errores.append("Campo 3 (rut cliente): longitud inválida, máximo 25")

    # Campo 4: nombre cliente, varchar2(80)
    if len(campos) > 4 and len(campos[4]) > 80:
        errores.append("Campo 4 (nombre cliente): longitud inválida, máximo 80")

    # Campo 5: prefijo teléfono, varchar2(5)
    if len(campos) > 5 and len(campos[5]) > 5:
        errores.append("Campo 5 (prefijo teléfono): longitud inválida, máximo 5")

    # Campo 6: teléfono, varchar2(13)
    if len(campos) > 6 and len(campos[6]) > 13:
        errores.append("Campo 6 (teléfono): longitud inválida, máximo 13")

    # Campo 7: prefijo móvil, varchar2(5)
    if len(campos) > 7 and len(campos[7]) > 5:
        errores.append("Campo 7 (prefijo móvil): longitud inválida, máximo 5")

    # Campo 8: teléfono móvil, varchar2(13)
    if len(campos) > 8 and len(campos[8]) > 13:
        errores.append("Campo 8 (teléfono móvil): longitud inválida, máximo 13")

    # Campo 9: recaudador 1, varchar2(20)
    if len(campos) > 9 and len(campos[9]) > 20:
        errores.append("Campo 9 (recaudador 1): longitud inválida, máximo 20")

    # Campo 10: fecha recaudador 1, DD/MM/YYYY HH:MI:SS
    if len(campos) > 10:
        error_fecha = validar_fecha_formato(campos[10], "Campo 10 (fecha recaudador 1)")
        if error_fecha:
            errores.append(error_fecha)

    # Campo 11: recaudador 2, varchar2(20) - PUEDE ESTAR VACÍO
    if len(campos) > 11 and campos[11].strip() and len(campos[11]) > 20:
        errores.append("Campo 11 (recaudador 2): longitud inválida, máximo 20")

    # Campo 12: fecha recaudador 2, DD/MM/YYYY HH:MI:SS - PUEDE ESTAR VACÍO
    if len(campos) > 12 and campos[12].strip():
        error_fecha = validar_fecha_formato(campos[12], "Campo 12 (fecha recaudador 2)")
        if error_fecha:
            errores.append(error_fecha)

    # Campo 13: cod producto SISREC, varchar2(6)
    if len(campos) > 13:
        campo13 = campos[13].strip()
        if campo13 and not (1 <= len(campo13) <= 6 and campo13.isalnum()):
            errores.append(f"Campo 13 (cod producto SISREC) inválido: '{campo13}'")

    # Campo 14: producto ICS, varchar2(20)
    if len(campos) > 14:
        campo14 = campos[14].strip()
        if len(campo14) > 20 or (campo14 and not campo14.isalnum()):
            errores.append(f"Campo 14 (producto ICS) inválido: '{campo14}'")

    # Campo 15: monto, number(15,2) 
    if len(campos) > 15:
        campo15 = campos[15].strip()
        if campo15 and not re.match(r'^\d{1,13}(\.\d{1,2})?$', campo15):
            errores.append(f"Campo 15 (monto) formato NUMBER(15,2) inválido: '{campo15}'")

    # Campo 16: código, varchar2(2)
    if len(campos) > 16:
        campo16 = campos[16].strip()
        if len(campo16) > 2:
            errores.append(f"Campo 16 (código): longitud inválida, máximo 2")

    # Campo 17: fecha, DD/MM/YYYY HH:MI:SS
    if len(campos) > 17:
        error_fecha = validar_fecha_formato(campos[17], "Campo 17 (fecha)")
        if error_fecha:
            errores.append(error_fecha)

    # Campo 18: estado, varchar2(1)
    if len(campos) > 18:
        campo18 = campos[18].strip()
        if len(campo18) > 1:
            errores.append(f"Campo 18 (estado): longitud inválida, máximo 1")

    # Campo 19: estado descripción, varchar2(20)
    if len(campos) > 19:
        campo19 = campos[19].strip()
        if len(campo19) > 20:
            errores.append(f"Campo 19 (estado descripción): longitud inválida, máximo 20")

    # Campo 20: fecha, DD/MM/YYYY HH:MI:SS
    if len(campos) > 20:
        error_fecha = validar_fecha_formato(campos[20], "Campo 20 (fecha)")
        if error_fecha:
            errores.append(error_fecha)

    # Campo 21: código numérico, varchar2(3)
    if len(campos) > 21:
        campo21 = campos[21].strip()
        if len(campo21) > 3:
            errores.append(f"Campo 21 (código numérico): longitud inválida, máximo 3")

    # Campo 22: flag S/N, varchar2(1)
    if len(campos) > 22:
        campo22 = campos[22].strip().upper()
        if campo22 not in ('S', 'N'):
            errores.append(f"Campo 22 (flag S/N): debe ser S o N, encontrado '{campos[22]}'")

    # Campo 23: código D, varchar2(1)
    if len(campos) > 23:
        campo23 = campos[23].strip()
        if len(campo23) > 1:
            errores.append(f"Campo 23 (código): longitud inválida, máximo 1")

    # Campo 24: flag S/N, varchar2(1)
    if len(campos) > 24:
        campo24 = campos[24].strip().upper()
        if campo24 not in ('S', 'N'):
            errores.append(f"Campo 24 (flag S/N): debe ser S o N, encontrado '{campos[24]}'")

    # Campo 25: area responsable, varchar2(3) - PUEDE ESTAR VACÍO
    if len(campos) > 25:
        campo25 = campos[25].strip()
        if campo25 and len(campo25) > 3:
            errores.append(f"Campo 25 (area responsable): longitud inválida, máximo 3")

    # Campo 26: flag creacion juicio, varchar2(1) - S o N - PUEDE ESTAR VACÍO
    if len(campos) > 26:
        campo26 = campos[26].strip().upper()
        if campo26 and campo26 not in ('S', 'N'):
            errores.append(f"Campo 26 (flag creacion juicio): debe ser S o N, encontrado '{campos[26]}'")

    return errores

# =============================
# Función: validación con resumen
# =============================
def validar_archivo(ruta_archivo):
    total_lineas = 0
    total_con_error = 0
    errores_por_tipo = {}
    
    print("🔍 === VALIDACIÓN DE ERRORES DE DATOS ===\n")
    
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        for i, linea in enumerate(f, 1):
            total_lineas += 1
            errores = validar_registro(linea)
            if errores:
                total_con_error += 1
                print(f"📍 Línea {i}:")
                for error in errores:
                    print(f"   ❌ {error}")
                    # Contar tipos de errores
                    tipo_error = error.split(':')[0] if ':' in error else error.split(' ')[0]
                    errores_por_tipo[tipo_error] = errores_por_tipo.get(tipo_error, 0) + 1
                print()

            # Mostrar progreso cada 10,000 líneas
            if total_lineas % 10000 == 0:
                print(f"📊 Procesadas {total_lineas} líneas...")

    # Resumen final
    print("=" * 60)
    if total_con_error == 0:
        print("🎉 ARCHIVO SIN ERRORES - VALIDACIÓN EXITOSA")
    else:
        print("📊 RESUMEN DE ERRORES:")
        print(f"   📁 Archivo: {ruta_archivo}")
        print(f"   📈 Total líneas: {total_lineas}")
        print(f"   ❌ Líneas con errores: {total_con_error}")
        print(f"   ✅ Líneas sin errores: {total_lineas - total_con_error}")
        print(f"   📊 Porcentaje de errores: {(total_con_error/total_lineas)*100:.1f}%")
        
        print("\n🔍 TIPOS DE ERRORES MÁS FRECUENTES:")
        errores_ordenados = sorted(errores_por_tipo.items(), key=lambda x: x[1], reverse=True)
        for tipo, cantidad in errores_ordenados[:10]:  # Top 10 errores
            print(f"   • {tipo}: {cantidad} ocurrencias")

# =============================
# Función: generar reporte TXT
# =============================
def generar_reporte(archivo_origen, archivo_reporte):
    errores_por_tipo = {}
    total_lineas = 0
    total_con_error = 0
    
    with open(archivo_origen, 'r', encoding='utf-8') as fin, open(archivo_reporte, 'w', encoding='utf-8') as fout:
        fout.write("REPORTE DE VALIDACIÓN DE ERRORES DE DATOS\n")
        fout.write("=" * 50 + "\n")
        fout.write(f"Archivo: {archivo_origen}\n")
        fout.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
        
        for i, linea in enumerate(fin, 1):
            total_lineas += 1
            errores = validar_registro(linea)
            if errores:
                total_con_error += 1
                fout.write(f"LÍNEA {i}:\n")
                for error in errores:
                    fout.write(f"  - {error}\n")
                    tipo_error = error.split(':')[0] if ':' in error else error.split(' ')[0]
                    errores_por_tipo[tipo_error] = errores_por_tipo.get(tipo_error, 0) + 1
                fout.write("\n")
        
        # Resumen
        fout.write("=" * 50 + "\n")
        fout.write("RESUMEN:\n")
        fout.write(f"Total líneas: {total_lineas}\n")
        fout.write(f"Líneas con errores: {total_con_error}\n")
        fout.write(f"Líneas sin errores: {total_lineas - total_con_error}\n")
        fout.write(f"Porcentaje de errores: {(total_con_error/total_lineas)*100:.1f}%\n\n")
        
        if errores_por_tipo:
            fout.write("TIPOS DE ERRORES:\n")
            errores_ordenados = sorted(errores_por_tipo.items(), key=lambda x: x[1], reverse=True)
            for tipo, cantidad in errores_ordenados:
                porcentaje = (cantidad / sum(errores_por_tipo.values())) * 100
                fout.write(f"{tipo}: {cantidad} ({porcentaje:.1f}%)\n")

# =============================
# Main
# =============================
if __name__ == "__main__":
    archivo_entrada = r"C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\dato_real.txt"
    archivo_reporte = r"C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\reporte_validacion_final.txt"

    validar_archivo(archivo_entrada)
    generar_reporte(archivo_entrada, archivo_reporte)
    print(f"\nReporte generado en: {archivo_reporte}")
