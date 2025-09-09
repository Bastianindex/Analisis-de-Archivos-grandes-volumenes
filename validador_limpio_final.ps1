#Requires -Version 5.1

<#
.SYNOPSIS
    Validador de errores de datos en archivos TXT (Versión Limpia)
.DESCRIPTION
    Versión optimizada para validación de errores de datos sin análisis de estructura
#>

param(
    [string]$RutaArchivo = "C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\dato_real.txt",
    [string]$RutaReporte = "C:\Users\basti\OneDrive\Escritorio\Analicis de txt py\reporte_validacion_powershell.txt"
)

# Función auxiliar para validar fechas
function Confirm-FechaFormato {
    param([string]$FechaString, [string]$NombreCampo)
    
    if ([string]::IsNullOrWhiteSpace($FechaString)) {
        return $null
    }
    
    if ($FechaString.Trim() -notmatch '^\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2}$') {
        return "$NombreCampo inválido: '$FechaString' (formato debe ser DD/MM/YYYY HH:MI:SS)"
    }
    return $null
}

# Función de validación de una línea
function Test-Registro {
    param([string]$Linea)
    
    $Campos = $Linea.Trim() -split ';'
    $Problemas = @()
    
    # Extender con vacíos para evitar errores de índice
    while ($Campos.Count -lt 27) {
        $Campos += ""
    }

    # Validaciones de campos
    if ($Campos.Count -gt 0 -and $Campos[0].Length -gt 25) {
        $Problemas += "Campo 0 (operación): longitud inválida, máximo 25"
    }

    if ($Campos.Count -gt 1) {
        $Grupo = $Campos[1].Trim()
        if ($Grupo.Length -ne 1) {
            $Problemas += "Campo 1 (Grupo): debe tener 1 carácter"
        }
        elseif ($Grupo -notin @("1", "5", "6")) {
            $Problemas += "Campo 1 (Grupo): valor inesperado '$Grupo'"
        }
    }

    if ($Campos.Count -gt 2 -and $Campos[2].Length -gt 20) {
        $Problemas += "Campo 2 (familia ICS): longitud inválida, máximo 20"
    }

    if ($Campos.Count -gt 3 -and $Campos[3].Length -gt 25) {
        $Problemas += "Campo 3 (rut cliente): longitud inválida, máximo 25"
    }

    if ($Campos.Count -gt 4 -and $Campos[4].Length -gt 80) {
        $Problemas += "Campo 4 (nombre cliente): longitud inválida, máximo 80"
    }

    if ($Campos.Count -gt 5 -and $Campos[5].Length -gt 5) {
        $Problemas += "Campo 5 (prefijo teléfono): longitud inválida, máximo 5"
    }

    if ($Campos.Count -gt 6 -and $Campos[6].Length -gt 13) {
        $Problemas += "Campo 6 (teléfono): longitud inválida, máximo 13"
    }

    if ($Campos.Count -gt 7 -and $Campos[7].Length -gt 5) {
        $Problemas += "Campo 7 (prefijo móvil): longitud inválida, máximo 5"
    }

    if ($Campos.Count -gt 8 -and $Campos[8].Length -gt 13) {
        $Problemas += "Campo 8 (teléfono móvil): longitud inválida, máximo 13"
    }

    if ($Campos.Count -gt 9 -and $Campos[9].Length -gt 20) {
        $Problemas += "Campo 9 (recaudador 1): longitud inválida, máximo 20"
    }

    if ($Campos.Count -gt 10) {
        $ResultadoFecha = Confirm-FechaFormato -FechaString $Campos[10] -NombreCampo "Campo 10 (fecha recaudador 1)"
        if ($ResultadoFecha) {
            $Problemas += $ResultadoFecha
        }
    }

    if ($Campos.Count -gt 11 -and $Campos[11].Trim() -and $Campos[11].Length -gt 20) {
        $Problemas += "Campo 11 (recaudador 2): longitud inválida, máximo 20"
    }

    if ($Campos.Count -gt 12 -and $Campos[12].Trim()) {
        $ResultadoFecha = Confirm-FechaFormato -FechaString $Campos[12] -NombreCampo "Campo 12 (fecha recaudador 2)"
        if ($ResultadoFecha) {
            $Problemas += $ResultadoFecha
        }
    }

    if ($Campos.Count -gt 13) {
        $Campo13 = $Campos[13].Trim()
        if ($Campo13 -and (-not ($Campo13.Length -ge 1 -and $Campo13.Length -le 6 -and $Campo13 -match '^[a-zA-Z0-9]+$'))) {
            $Problemas += "Campo 13 (cod producto SISREC) inválido: '$Campo13'"
        }
    }

    if ($Campos.Count -gt 14) {
        $Campo14 = $Campos[14].Trim()
        if ($Campo14.Length -gt 20 -or ($Campo14 -and $Campo14 -notmatch '^[a-zA-Z0-9]*$')) {
            $Problemas += "Campo 14 (producto ICS) inválido: '$Campo14'"
        }
    }

    if ($Campos.Count -gt 15) {
        $Campo15 = $Campos[15].Trim()
        if ($Campo15 -and $Campo15 -notmatch '^\d{1,13}(\.\d{1,2})?$') {
            $Problemas += "Campo 15 (monto) formato NUMBER(15,2) inválido: '$Campo15'"
        }
    }

    if ($Campos.Count -gt 16) {
        $Campo16 = $Campos[16].Trim()
        if ($Campo16.Length -gt 2) {
            $Problemas += "Campo 16 (código): longitud inválida, máximo 2"
        }
    }

    if ($Campos.Count -gt 17) {
        $ResultadoFecha = Confirm-FechaFormato -FechaString $Campos[17] -NombreCampo "Campo 17 (fecha)"
        if ($ResultadoFecha) {
            $Problemas += $ResultadoFecha
        }
    }

    if ($Campos.Count -gt 18) {
        $Campo18 = $Campos[18].Trim()
        if ($Campo18.Length -gt 1) {
            $Problemas += "Campo 18 (estado): longitud inválida, máximo 1"
        }
    }

    if ($Campos.Count -gt 19) {
        $Campo19 = $Campos[19].Trim()
        if ($Campo19.Length -gt 20) {
            $Problemas += "Campo 19 (estado descripción): longitud inválida, máximo 20"
        }
    }

    if ($Campos.Count -gt 20) {
        $ResultadoFecha = Confirm-FechaFormato -FechaString $Campos[20] -NombreCampo "Campo 20 (fecha)"
        if ($ResultadoFecha) {
            $Problemas += $ResultadoFecha
        }
    }

    if ($Campos.Count -gt 21) {
        $Campo21 = $Campos[21].Trim()
        if ($Campo21.Length -gt 3) {
            $Problemas += "Campo 21 (código numérico): longitud inválida, máximo 3"
        }
    }

    if ($Campos.Count -gt 22) {
        $Campo22 = $Campos[22].Trim().ToUpper()
        if ($Campo22 -notin @('S', 'N')) {
            $Problemas += "Campo 22 (flag S/N): debe ser S o N, encontrado '$($Campos[22])'"
        }
    }

    if ($Campos.Count -gt 23) {
        $Campo23 = $Campos[23].Trim()
        if ($Campo23.Length -gt 1) {
            $Problemas += "Campo 23 (código): longitud inválida, máximo 1"
        }
    }

    if ($Campos.Count -gt 24) {
        $Campo24 = $Campos[24].Trim().ToUpper()
        if ($Campo24 -notin @('S', 'N')) {
            $Problemas += "Campo 24 (flag S/N): debe ser S o N, encontrado '$($Campos[24])'"
        }
    }

    if ($Campos.Count -gt 25) {
        $Campo25 = $Campos[25].Trim()
        if ($Campo25 -and $Campo25.Length -gt 3) {
            $Problemas += "Campo 25 (area responsable): longitud inválida, máximo 3"
        }
    }

    if ($Campos.Count -gt 26) {
        $Campo26 = $Campos[26].Trim().ToUpper()
        if ($Campo26 -and $Campo26 -notin @('S', 'N')) {
            $Problemas += "Campo 26 (flag creacion juicio): debe ser S o N, encontrado '$($Campos[26])'"
        }
    }

    return $Problemas
}

# Función principal de validación
function Invoke-ValidacionArchivo {
    param([string]$RutaArchivo)
    
    $TotalLineas = 0
    $TotalConProblemas = 0
    $ProblemasPorTipo = @{}
    
    Write-Host "🔍 === VALIDACIÓN DE DATOS ===" -ForegroundColor Cyan
    Write-Host ""
    
    $Contenido = Get-Content -Path $RutaArchivo -Encoding UTF8
    
    foreach ($Linea in $Contenido) {
        $TotalLineas++
        $Problemas = Test-Registro -Linea $Linea
        
        if ($Problemas.Count -gt 0) {
            $TotalConProblemas++
            Write-Host "📍 Línea $TotalLineas`:" -ForegroundColor Yellow
            foreach ($Problema in $Problemas) {
                Write-Host "   ❌ $Problema" -ForegroundColor Red
                $TipoProblema = if ($Problema -match ':') { $Problema.Split(':')[0] } else { $Problema.Split(' ')[0] }
                $ProblemasPorTipo[$TipoProblema] = $ProblemasPorTipo[$TipoProblema] + 1
            }
            Write-Host ""
        }

        if ($TotalLineas % 10000 -eq 0) {
            Write-Host "📊 Procesadas $TotalLineas líneas..." -ForegroundColor Blue
        }
    }

    # Resumen final
    Write-Host ("=" * 60) -ForegroundColor Gray
    if ($TotalConProblemas -eq 0) {
        Write-Host "🎉 ARCHIVO SIN PROBLEMAS - VALIDACIÓN EXITOSA" -ForegroundColor Green
    }
    else {
        Write-Host "📊 RESUMEN:" -ForegroundColor Yellow
        Write-Host "   📁 Archivo: $RutaArchivo" -ForegroundColor White
        Write-Host "   📈 Total líneas: $TotalLineas" -ForegroundColor White
        Write-Host "   ❌ Líneas con problemas: $TotalConProblemas" -ForegroundColor Red
        Write-Host "   ✅ Líneas sin problemas: $($TotalLineas - $TotalConProblemas)" -ForegroundColor Green
        $PorcentajeProblemas = [math]::Round(($TotalConProblemas / $TotalLineas) * 100, 1)
        Write-Host "   📊 Porcentaje de problemas: $PorcentajeProblemas%" -ForegroundColor White
        
        Write-Host "`n🔍 TIPOS DE PROBLEMAS MÁS FRECUENTES:" -ForegroundColor Magenta
        $ProblemasOrdenados = $ProblemasPorTipo.GetEnumerator() | Sort-Object Value -Descending | Select-Object -First 10
        foreach ($Item in $ProblemasOrdenados) {
            Write-Host "   • $($Item.Key): $($Item.Value) ocurrencias" -ForegroundColor White
        }
    }
}

# Función para generar reporte
function New-Reporte {
    param([string]$ArchivoOrigen, [string]$ArchivoReporte)
    
    $ProblemasPorTipo = @{}
    $TotalLineas = 0
    $TotalConProblemas = 0
    
    $Contenido = Get-Content -Path $ArchivoOrigen -Encoding UTF8
    
    $ReporteContent = @()
    $ReporteContent += "REPORTE DE VALIDACIÓN DE DATOS"
    $ReporteContent += "=" * 50
    $ReporteContent += "Archivo: $ArchivoOrigen"
    $ReporteContent += "Fecha: $(Get-Date -Format 'dd/MM/yyyy HH:mm:ss')"
    $ReporteContent += ""
    
    foreach ($Linea in $Contenido) {
        $TotalLineas++
        $Problemas = Test-Registro -Linea $Linea
        
        if ($Problemas.Count -gt 0) {
            $TotalConProblemas++
            $ReporteContent += "LÍNEA $TotalLineas`:"
            foreach ($Problema in $Problemas) {
                $ReporteContent += "  - $Problema"
                $TipoProblema = if ($Problema -match ':') { $Problema.Split(':')[0] } else { $Problema.Split(' ')[0] }
                $ProblemasPorTipo[$TipoProblema] = $ProblemasPorTipo[$TipoProblema] + 1
            }
            $ReporteContent += ""
        }
    }
    
    # Resumen
    $ReporteContent += "=" * 50
    $ReporteContent += "RESUMEN:"
    $ReporteContent += "Total líneas: $TotalLineas"
    $ReporteContent += "Líneas con problemas: $TotalConProblemas"
    $ReporteContent += "Líneas sin problemas: $($TotalLineas - $TotalConProblemas)"
    $PorcentajeProblemas = [math]::Round(($TotalConProblemas / $TotalLineas) * 100, 1)
    $ReporteContent += "Porcentaje de problemas: $PorcentajeProblemas%"
    $ReporteContent += ""
    
    if ($ProblemasPorTipo.Count -gt 0) {
        $ReporteContent += "TIPOS DE PROBLEMAS:"
        $ProblemasOrdenados = $ProblemasPorTipo.GetEnumerator() | Sort-Object Value -Descending
        $TotalProblemas = ($ProblemasPorTipo.Values | Measure-Object -Sum).Sum
        foreach ($Item in $ProblemasOrdenados) {
            $Porcentaje = [math]::Round(($Item.Value / $TotalProblemas) * 100, 1)
            $ReporteContent += "$($Item.Key): $($Item.Value) ($Porcentaje%)"
        }
    }
    
    $ReporteContent | Out-File -FilePath $ArchivoReporte -Encoding UTF8
}

# Ejecución principal
try {
    if (-not (Test-Path $RutaArchivo)) {
        Write-Host "El archivo no existe: $RutaArchivo" -ForegroundColor Red
        exit 1
    }
    
    Invoke-ValidacionArchivo -RutaArchivo $RutaArchivo
    New-Reporte -ArchivoOrigen $RutaArchivo -ArchivoReporte $RutaReporte
    Write-Host "`nReporte generado en: $RutaReporte" -ForegroundColor Green
}
catch {
    Write-Host "Se produjo un problema durante la validación: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
