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

def validar_campo_pendiente(campo_valor, numero_campo, nombre_campo):
    """
    Función temporal para campos 14-17 que están pendientes de definición.
    Permite valores nulos/vacíos mientras se definen las reglas específicas.
    Retorna None (sin error) para mantener la funcionalidad del array sin alterar el txt
    """
    # Por ahora acepta cualquier valor incluyendo vacío
    # TODO: Definir validaciones específicas para cada campo cuando se conozcan los requisitos
    return None

# =============================
# Función de validación de una línea (CAMBIADO A 28 CAMPOS)
# =============================
def validar_registro(linea):
    campos = linea.strip().split(';')
    errores = []

    # Validar cantidad de campos (CAMBIADO A 28)
    if len(campos) != 28:
        errores.append(f"ESTRUCTURA: {len(campos)} campos (esperados: 28)")
        # NO RETORNAR AQUÍ - Continuar validando los campos que existen
        
    # Si hay menos de 28 campos, extender con vacíos para evitar errores de índice
    while len(campos) < 28:
        campos.append('')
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

def validar_campo_pendiente(campo_valor, numero_campo, nombre_campo):
    """
    Función temporal para campos 14-17 que están pendientes de definición.
    Permite valores nulos/vacíos mientras se definen las reglas específicas.
    Retorna None (sin error) para mantener la funcionalidad del array sin alterar el txt
    """
    # Por ahora acepta cualquier valor incluyendo vacío
    # TODO: Definir validaciones específicas para cada campo cuando se conozcan los requisitos
    return None

# =============================
# Función de validación de una línea
# =============================
def validar_registro(linea):
    campos = linea.strip().split(';')
    errores = []

    # Validar cantidad de campos (ahora con campo 28: fecha pago cliente en linea)
    if len(campos) != 31:
        errores.append(f"ESTRUCTURA: {len(campos)} campos (esperados: 31)")
        # NO RETORNAR AQUÍ - Continuar validando los campos que existen
        
    # Si hay menos de 31 campos, extender con vacíos para evitar errores de índice
    while len(campos) < 31:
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

    # NOTA: En la estructura de 27 campos (índices 0-26):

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

    # Campo 27: tipo de juicio/proceso, varchar2(20)
    if len(campos) > 27:
        campo27 = campos[27].strip()
        if len(campo27) > 20:
            errores.append(f"Campo 27 (tipo de juicio/proceso): longitud inválida, máximo 20")

    # Campo 28: fecha pago cliente en linea, DD/MM/YYYY HH:MI:SS
    if len(campos) > 28:
        error_fecha = validar_fecha_formato(campos[28], "Campo 28 (fecha pago cliente en linea)")
        if error_fecha:
            errores.append(error_fecha)

    

    return errores

# =============================
# Función: analizar estructura del archivo PRIMERO
# =============================
def analizar_estructura_archivo(ruta_archivo):
    """
    Analiza la estructura del archivo y muestra qué contiene cada campo
    antes de hacer la validación formal
    """
    print("📊 === ANÁLISIS DE ESTRUCTURA DEL ARCHIVO ===\n")
    
    # Definir nombres esperados de campos
    nombres_campos = {
        0: "Operación (varchar2(25))",
        1: "Grupo (varchar2(1) - 1,5,6)",
        2: "Familia ICS (varchar2(20))",
        3: "RUT cliente (varchar2(25))",
        4: "Nombre cliente (varchar2(80))",
        5: "Prefijo teléfono (varchar2(5))",
        6: "Teléfono (varchar2(13))",
        7: "Prefijo móvil (varchar2(5))",
        8: "Teléfono móvil (varchar2(13))",
        9: "Recaudador 1 (varchar2(20))",
        10: "Fecha recaudador 1 (DD/MM/YYYY HH:MI:SS)",
        11: "Recaudador 2 (varchar2(20))",
        12: "Fecha recaudador 2 (DD/MM/YYYY HH:MI:SS)",
        13: "Cod producto SISREC (varchar2(6))",
        14: "Producto ICS (varchar2(20))",
        15: "Monto (number(15,2))",
        16: "Código (varchar2(2))",
        17: "Fecha (DD/MM/YYYY HH:MI:SS)",
        18: "Estado (varchar2(1))",
        19: "Estado descripción (varchar2(20))",
        20: "Fecha (DD/MM/YYYY HH:MI:SS)",
        21: "Código numérico (varchar2(3))",
        22: "Flag S/N (varchar2(1))",
        23: "Código D (varchar2(1))",
        24: "Flag S/N (varchar2(1))",
        25: "Area responsable (varchar2(3))",
        26: "Flag creación juicio (varchar2(1) - S/N)",
        27: "Tipo de juicio/proceso (varchar2(20))",
        28: "Fecha pago cliente en línea (DD/MM/YYYY HH:MI:SS)",
        29: "Campo adicional 29",
        30: "Campo adicional 30"
    }
    
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        primera_linea = f.readline().strip()
        campos = primera_linea.split(';')
        
        print(f"📁 Archivo: {ruta_archivo}")
        print(f"📈 Campos encontrados: {len(campos)}")
        print(f"📈 Campos esperados: 31")
        print(f"{'✅' if len(campos) == 31 else '❌'} Estado: {'ESTRUCTURA CORRECTA' if len(campos) == 31 else f'FALTAN {31 - len(campos)} CAMPOS'}")
        print("\n" + "=" * 80)
        print("📋 CONTENIDO POR CAMPO:")
        print("=" * 80)
        
        # Mostrar campos existentes
        for i, campo in enumerate(campos):
            nombre_campo = nombres_campos.get(i, f"Campo desconocido {i}")
            valor_mostrar = campo if len(campo) <= 50 else campo[:47] + "..."
            estado = "✅" if campo.strip() else "⚪"
            print(f"{estado} Campo {i:2d}: {nombre_campo}")
            print(f"           Valor: '{valor_mostrar}'")
            if len(campo) > 50:
                print(f"           Longitud: {len(campo)} caracteres")
            print()
        
        # Mostrar campos faltantes
        if len(campos) < 31:
            print("❌ CAMPOS FALTANTES:")
            print("-" * 50)
            for i in range(len(campos), 31):
                nombre_campo = nombres_campos.get(i, f"Campo {i}")
                print(f"❌ Campo {i:2d}: {nombre_campo}")
            print()

# =============================
# Función: imprimir en consola MEJORADA
# =============================
def analizar_archivo(ruta_archivo):
    total_lineas = 0
    total_con_error = 0
    errores_por_tipo = {}
    
    print("🔍 === ANÁLISIS DETALLADO DE ERRORES ===\n")
    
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
                print()  # Línea en blanco para separar

    # Resumen final
    print("=" * 80)
    if total_con_error == 0:
        print("🎉 ARCHIVO SIN ERRORES - VALIDACIÓN EXITOSA")
        mensaje = f"✅ Archivo validado correctamente ({total_lineas} líneas): {ruta_archivo}"
    else:
        print("📊 RESUMEN DE ERRORES ENCONTRADOS:")
        print(f"   📁 Archivo: {ruta_archivo}")
        print(f"   📈 Total líneas: {total_lineas}")
        print(f"   ❌ Líneas con errores: {total_con_error}")
        print(f"   ✅ Líneas sin errores: {total_lineas - total_con_error}")
        print(f"   📊 Porcentaje de errores: {(total_con_error/total_lineas)*100:.1f}%")
        
        print("\n🔍 TIPOS DE ERRORES MÁS FRECUENTES:")
        errores_ordenados = sorted(errores_por_tipo.items(), key=lambda x: x[1], reverse=True)
        for tipo, cantidad in errores_ordenados[:5]:  # Top 5 errores
            print(f"   • {tipo}: {cantidad} ocurrencias")
        
        mensaje = f"❌ Archivo con errores ({total_con_error}/{total_lineas} líneas afectadas)"

    borde = '+' + '-' * (len(mensaje) + 2) + '+'
    print(f"\n{borde}")
    print(f"| {mensaje} |")
    print(borde)

# =============================
# Función: generar reporte TXT MEJORADO
# =============================
def contar_campos_archivo(origen, destino):
    errores_por_tipo = {}
    total_lineas = 0
    total_con_error = 0
    
    with open(origen, 'r', encoding='utf-8') as fin, open(destino, 'w', encoding='utf-8') as fout:
        fout.write("=" * 80 + "\n")
        fout.write("🔍 REPORTE DETALLADO DE VALIDACIÓN\n")
        fout.write("=" * 80 + "\n\n")
        
        for i, linea in enumerate(fin, 1):
            total_lineas += 1
            errores = validar_registro(linea)
            if errores:
                total_con_error += 1
                fout.write(f"📍 LÍNEA {i}:\n")
                for error in errores:
                    fout.write(f"   ❌ {error}\n")
                    # Contar tipos de errores
                    tipo_error = error.split(':')[0] if ':' in error else error.split(' ')[0]
                    errores_por_tipo[tipo_error] = errores_por_tipo.get(tipo_error, 0) + 1
                fout.write("\n")
        
        # Escribir resumen
        fout.write("=" * 80 + "\n")
        fout.write("📊 RESUMEN EJECUTIVO\n")
        fout.write("=" * 80 + "\n")
        fout.write(f"📁 Archivo analizado: {origen}\n")
        fout.write(f"📈 Total de líneas: {total_lineas}\n")
        fout.write(f"❌ Líneas con errores: {total_con_error}\n")
        fout.write(f"✅ Líneas sin errores: {total_lineas - total_con_error}\n")
        fout.write(f"📊 Porcentaje de errores: {(total_con_error/total_lineas)*100:.1f}%\n\n")
        
        if errores_por_tipo:
            fout.write("🔍 ANÁLISIS DE ERRORES POR TIPO:\n")
            fout.write("-" * 50 + "\n")
            errores_ordenados = sorted(errores_por_tipo.items(), key=lambda x: x[1], reverse=True)
            for tipo, cantidad in errores_ordenados:
                porcentaje = (cantidad / sum(errores_por_tipo.values())) * 100
                fout.write(f"{tipo}: {cantidad} ocurrencias ({porcentaje:.1f}%)\n")
        else:
            fout.write("🎉 ¡ARCHIVO SIN ERRORES - VALIDACIÓN EXITOSA!\n")

# =============================
# Main unificado
# =============================
if __name__ == "__main__":
    origen = r"C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\dato_real.txt"
    destino = r"C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\reporte_campos.txt"

    # PASO 1: Analizar estructura del archivo
    analizar_estructura_archivo(origen)
    
    # PASO 2: Validación formal con errores
    analizar_archivo(origen)         # Muestra en consola
    contar_campos_archivo(origen, destino)  # Genera reporte
    print(f"Reporte generado en: {destino}")
