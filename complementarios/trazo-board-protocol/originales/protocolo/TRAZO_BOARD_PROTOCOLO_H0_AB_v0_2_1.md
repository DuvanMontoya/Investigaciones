# Trazo Board — Protocolo de ingeniería experimental H0-A / H0-B

**Versión:** 0.2.1 · **Fecha:** 21 de noviembre de 2026  
**Estado:** diseño experimental; **ninguna prueba de hardware se ha ejecutado**.  
**Objetivo:** determinar si un sistema estereoscópico de sensores ópticos de obturador global y balizas instrumentadas puede reconstruir la posición **real de contacto** de un marcador de tinta borrable, con incertidumbre cuantificada, para suministrar a Trazo eventos nativos de tinta. **Sin proyector**. No se certifican en esta fase ni la pigmentación real, ni el borrado físico ni el producto final.

## 0. Decisión de arquitectura y reglas de inversión

- **H0-A:** medición angular y triangulación de **una baliza** en dos cámaras; caracteriza óptica, geometría, oclusiones y sincronía. No permite medir la punta inclinada sin compensar su desplazamiento geométrico.
- **H0-B:** dos balizas axiales, estimación de eje, punta real y contacto; se investiga precisión estática y dinámica. Los dos puntos no observan el *roll* alrededor del eje.
- **H0-C (posterior):** redundancia de cuatro cámaras. No se presupone cobertura completa ni precisión uniforme sin simular y medir campos de visión, oclusiones, reflectancia y geometría.
- **H0-D (posterior):** cámara de inspección de tinta y borrado físico. Separada de la captura instantánea de movimiento.
- **H0-E (posterior):** adaptador C++20/Qt a `InkCanvas`, `ink::Sample`, `Document` y `DocumentChange` de Trazo. Un único motor vectorial, sin segundo modelo documental.

**Política de compra:** no adquirir componentes de producción ni cuatro cámaras. Resolver primero óptica, interfaz IR, disparo y disponibilidad de lentes con el SKU exacto. Reutilizar Pi 5, placas y material existente si los hay. Conservar el H0 para caracterizar componentes independientemente de la solución industrial final.

### 0.1 Dos rutas de cámaras, deliberadamente separadas

| Ruta | Uso pertinente | Límite / bloqueo a comprobar | Gate de compra |
|---|---|---|---|
| **2 × Raspberry Pi Global Shutter Camera (Sony IMX296, 1456×1088, hasta 60 fps)** | Estéreo, calibración, precisión estática y movimiento lento; disparo externo `XTR` documentado | XTR requiere modificación/soldadura según revisión (R11); nivel **1,8 V**; filtro IR Hoya CM500 integrado, retirada irreversible y sin garantía; **lente C/CS gran angular no viene resuelta por el sensor**. Una lente oficial de 6 mm da ~45° HFOV, insuficiente para ciertas ubicaciones | Verificar angular real de lente compatible, transmisión @850 nm, exposición/disparo; asumir 60 fps como techo nominal, no 120 Hz de producto |
| **1 × OV9281 MIPI para compatibilidad → segundo módulo idéntico tras validación** | Experimentos de alta tasa y posible migración hacia ≥120 fps | Versión de placa, `FSIN`, driver, ROI *real en el sensor*, fps disparados, montaje M12, filtros IR. **Algunos SKU OV9281 incorporan corte IR de 650 nm y no sirven para balizas 850 nm** | Confirmación por escrito y pruebas de un SKU exacto antes del segundo |

**Nunca extrapolar** especificaciones del silicio a las del módulo físico, kernel, librería o puerto CSI. La Pi 5 acepta dos cámaras CSI simultáneas, pero la sincronización física y las marcas temporales se validan por separado.

### 0.2 Condiciones eléctricas de seguridad

- Determinar tensión, forma y polaridad de la entrada de disparo **de la placa exacta** antes de conectarla. El `XTR` de la GS Camera es de 1,8 V; no inyectar 3,3 V directamente.
- Generar IR con corriente limitada por hardware, driver y alimentación adecuados. No extrapolar seguridad ocular de la invisibilidad de 850 nm; estudiar exposición/IEC 62471 en una versión final. **No utilizar láseres IR expuestos.**
- No retirar filtros IR ni componentes SMD por defecto: tratarlos como intervenciones opcionales documentadas, con riesgo de daño y pérdida de garantía.
- Usar masa común, cables de disparo protegidos, medición de nivel en el pin receptor y registro de alimentación, temperatura y configuración.

## 1. Sistema de coordenadas y patrones de referencia

- Banco inicial: superficie rígida aproximada de **600 × 450 mm**. Objetivo ulterior de estudio: **1200 × 900 mm**; ninguna conclusión de banco pequeño se extrapola por área sin prueba a tamaño final.
- Coordenadas mundo: `X` derecha, `Y` abajo, `Z` perpendicular al tablero **hacia el usuario**; superficie física `Z=0`.
- Dos cámaras inicialmente próximas a las esquinas superiores, con posiciones medidas `C1`, `C2`; incluir separación, retranqueo lateral, elevación `Zc`, orientación de lentes, altura del marcador y libertad del agarre.
- Calibrar intrínsecos/distorsión individual, extrínsecos estéreo, referencias al tablero y un **volumen 3D** de posiciones del marcador, por ejemplo `0≤Z≤150 mm` y diferentes inclinaciones del patrón ChArUco. No limitar la estimación 3D a capturas con patrón plano en `Z=0`.
- Separar por completo los datos usados para ajustar el sistema y los de **verificación independiente** (patrones/poses/instalaciones), con incertidumbre de patrón y fijaciones medida y registrada.
- Registrar escala, incertidumbre y referencia mecánica del patrón. La impresión a escala 100 % no equivale a metrología: comprobar distancias con instrumento apropiado.

## 2. Modelo óptico, campo de visión y centroides

### 2.1 Respuesta angular local

Para una cámara rectilínea de ancho 1280 px y HFOV=100°:

\[
 f_{\rm px}=\frac{1280}{2\tan 50^\circ}\simeq 537.0\ \text{px},\qquad
 \frac{\mathrm d\theta}{\mathrm dx}=\frac{\cos^2\theta}{f_{\rm px}}.
\]

En eje óptico, un error angular de `0,5 mrad` equivale a `σ_px≈0,269 px`; en el extremo ideal `θ=±50°`, el mismo error angular permite alrededor de `0,65 px`. Estas cifras **no** incluyen distorsión calibrada, imperfecciones de lente, sensor ni variabilidad del emisor. Una lente *fisheye* equidistante no cumple el modelo rectilíneo; calibrar el modelo real.

### 2.2 Baliza como objeto de medida, no píxel ideal

- Barrer foco, exposición, ganancia y corriente IR para obtener perfiles no saturados, preferiblemente de varios píxeles de anchura. **4–8 px de diámetro es un punto inicial de ensayo, no una garantía universal**; establecer ancho según MTF y distancia.
- Registrar distribución de intensidades, SNR/SBR, fracción de píxeles saturados, residuos de ajuste y centroide por cámara.
- Comparar centroide ponderado, ajuste gaussiano y modelo calibrado de PSF; validar con desplazamientos mecánicos subpíxel y variación de brillo.
- Tratar `σ_px=0,05–0,15 px` como hipótesis experimental, nunca como propiedad comercial acreditada.
- Ensayar rotación axial y sombreados parciales de LEDs/difusores. Esfera y anillo no son centroides perfectos por definición.

### 2.3 Verificación de FOV tridimensional y ROI

El marcador con dos balizas tiene separación axial `d≈100 mm`; la distancia de la baliza cercana a la punta **no se fija inicialmente**: se determina por holgura mecánica (`h1≈9–12 mm` es una hipótesis de partida para anillos de radio 6–7 mm y escritura hasta 45°). En orientación normal la altura de P2 depende de ese valor y de la separación axial (según contacto real); al inclinarlo también cambia su coordenada XY. Simular campos completos, no solo el ángulo de elevación.

Un ROI de `1280×400` equivale a un VFOV aproximado de `40,8°` **solo** para lente rectilínea HFOV=100° y recorte a lo ancho completo; además importa dónde esté situado ese ROI. Un ROI procesado en el host puede **no reducir tiempo de lectura ni mejorar fps**. Confirmar registros/modos reales del sensor, distorsión y foco.

**Gate de FOV:** dibujar un mapa de toda el área H0 con ambas balizas en inclinaciones 0°, 30° y 45°, 4 orientaciones azimutales y diferentes giros axiales; identificar puntos con menos de dos vistas válidas. H0 con solo dos cámaras debe excluir y reportar explícitamente regiones geométricamente degeneradas.

## 3. Diseño de balizas y contacto

### 3.1 H0-A: una baliza activa cableada

Un LED IR y un difusor conocido, alimentados por cable, sujetos a una posición medida cerca de la punta. Registrar excentricidad, orientación y desplazamiento axial. No atribuir detección de contacto solo a ver una fuente luminosa.

### 3.2 H0-B: doble baliza axial

- **P1, frontal:** probar anillo óptico o referencia coaxial próxima a la punta; medir descentramiento radial y sensibilidad al agarre. El anillo multi-LED puede producir sesgo por iluminación angular desigual.
- **P2, trasera:** probar emisor difuso centrado en eje (esfera o domo) y verificar cambio de centroide con el punto de vista, no dar uniformidad por supuesta.
- Medir con calibre/montaje de referencia la separación `d`, offset `h1`, descentramiento y flexión real del marcador.
- Un sensor de contacto dedicado y calibrado se incorpora en H0-B1 (histéresis, rebote mecánico y marcas temporales). Un IMU puede añadirse para diagnóstico, pero no para tapar errores de visión o aportar rumbo absoluto imaginario.

Para dos posiciones tridimensionales colineales y conocidas:

\[
\widehat{\boldsymbol P}_{tip}=\left(1+\frac{h_1}{d}\right)\widehat{\boldsymbol P}_{1}-\frac{h_1}{d}\widehat{\boldsymbol P}_{2}.
\]

La amplificación de desviación estándar `√[(1+h1/d)²+(h1/d)²]≈1,126` con `h1/d=0,12` se aplica solo a ruido **isotrópico, independiente e idéntico**; en general propagar **covarianza y sesgos** de las dos triangulaciones, incluida su correlación.

**Desgaste de punta:** determinar `h1` en distintas posturas de contacto, no corregirlo fotograma a fotograma en función de `Z` sin validar la precisión de profundidad. Estimar parámetro lentamente y con control de deriva, e informar cuándo se vuelve no observable.

### 3.3 Identidad de balizas

La geometría rígida puede reconocer un objeto en un fotograma, pero **no basta** para distinguir dos marcadores idénticos. Una modulación temporal de intensidad conserva localización en cada fotograma si el SNR y el algoritmo lo permiten, pero necesita varios fotogramas para decodificar identidad: registrar latencia de identificación, confusiones y fallos por exposición ocluida. No cambiar el color de Trazo por una identidad todavía no validada.

## 4. H0-A0 — Protocolo de sincronización metrológica

### 4.1 Lo que no prueba un LED de referencia

Una barra de 8 LEDs que cambia cada 100 µs y se fotografía durante 200 µs **puede servir como indicador grueso o detector de desfases grandes**, pero observar los mismos dos LED no prueba por sí mismo que `|Δt|<0,1–0,2 ms`: existen ambigüedades de fase, transiciones parciales, patrones periódicos y cuantización temporal. No equiparar timestamps de llegada DMA o búfer al instante de exposición.

### 4.2 Ensayo propuesto, en dos niveles

**Nivel 1 — Instrumentación eléctrica:**
1. Registrar `FSIN/XTR` **en cada entrada física** con analizador lógico u osciloscopio que resuelva suficientemente la escala de microsegundos; medir flancos, niveles, ancho, oscilaciones, jitter y contador de triggers. Confirmar el circuito de adaptación de 1,8 V.
2. Capturar 10.000 o más pulsos por tasa (p. ej. 30/60 Hz para IMX296; 60/90/120 Hz solo si el OV9281 específico lo soporta). Desactivar autoexposición/ganancia; registrar frames recibidos, perdidos, duplicados y emparejados.
3. No confundir alineación de pulsos eléctricos con alineación óptica efectiva: las cámaras pueden tener retardo interno distinto.

**Nivel 2 — Exposición óptica real:**
1. Colocar un objetivo temporal activo **visible simultáneamente** por ambas cámaras. Generar pulsos de luz cortos calibrados y con temporización medida en el emisor (fotodiodo + osciloscopio si están disponibles).
2. Barrer su fase respecto de cada disparo sobre intervalos densos de resolución conocida. Determinar las curvas de respuesta intensidad-vs-desfase de cada cámara, estimar **inicio, fin y punto medio de exposición** y sus intervalos de confianza. Usar secuencias codificadas no periódicas o dither de fase para evitar coincidencias ambiguas.
3. Repetir al cambiar exposición, FPS, temperatura, ROI y reinicio de controladores; comparar diferencias entre cámaras. Una barra secuencial de LEDs puede incorporarse como diagnóstico, **no** como único certificado de sincronía sub-0,2 ms.
4. Si el módulo expone señal de estrobo/`exposure-active` verificable por fabricante, contrastarla con el método óptico; no asumir que `FSIN` coincide exactamente con la apertura del sensor.

**Go H0-A0:** emparejamiento de frames sin mezcla de ciclos, tasa real conocida, estimación óptica de desfase con incertidumbre explícita; objetivo inicial `P95 |Δt_exposición|≤0,2 ms` cuando se busque error de movimiento ≤0,3 mm a 1,5 m/s. Si la resolución de medida es insuficiente, declarar `NO VERIFICADO`, no aprobado.

## 5. H0-A1 — Calibración estereoscópica y volumen de medida

1. Calibrar intrínsecos y distorsión con ChArUco en toda la imagen; incluir bordes.
2. Calibrar extrínsecos de cámaras en posiciones y orientaciones variadas dentro de `0≤Z≤150 mm`, siempre observadas simultáneamente; reservar poses y patrones independientes para prueba. Ajustar extrínsecos rígidos de cada cámara respecto al mundo. Fijar por separado `Z=0` físico.
3. Validar con puntos reales de verdad terreno **no usados** para calibrar, medidos en milímetros, y mediante patrón mecánico fuera de plano; registrar error por región, profundidad, sesión y remonte.
4. Mapear GDOP / covarianza. Para dos cámaras de esquina superior, los rayos próximos a su línea de base tienen condicionamiento muy malo; excluir esa franja **solo de la meta local H0**, pero medirla e informarla.
5. Registrar distorsión residual, sesgo de centroide, rigidez del soporte, inclinación y cambios térmicos.

**Go H0-A1:** mapa explícito de cobertura/condicionamiento y reproducibilidad de extrínsecos; no aprobar por bajo error de reproyección en imágenes de entrenamiento solamente.

## 6. H0-A2 — Seguimiento de una baliza (medidas útiles)

1. Extraer puntos `x_px,y_px`, intensidad máxima y total, área, covarianza, máscara de saturación y calidad del ajuste. Sin autoexposición.
2. Triangular por mínimos cuadrados ponderados y rayos calibrados; reportar condición de la matriz y residual reproyectado, no solamente coordenadas.
3. Ensayar ≥9×7 puntos estáticos independientes por sesión, incluyendo extremos, durante ≥3 sesiones con desmontaje/recalibración. Para cada punto, medir jitter y sesgo; para P95 de precisión utilizar unidades de muestreo independientes por pose/sesión.
4. Barrer brillo, desenfoque, rotación del difusor, luz ambiental, reflejos y proximidad a bordes.
5. En trayectorias dinámicas usar **verdad terreno temporal independiente** (etapa motorizada/encoder o marcador mecánico con referencia externa); las líneas realizadas a mano no validan error absoluto. Ensayar velocidades contrastadas 0,1/0,5/1,0/1,5 m/s si la mecánica lo permite.
6. Registrar disponibilidad de observaciones y latencia separada de precisión. Informar `unobservable` en vez de inventar posición cuando falte visibilidad.

**Go H0-A2:** objetivo exploratorio de error posicional P95 ≤2 mm en volumen/región bien condicionados y definidos; resultados repetibles en sesiones independientes. H0-A **no** acredita precisión de la punta inclinada.

## 7. H0-B0 — Dos balizas, reconstrucción 3D y autodiagnóstico

1. Medir `d` y `h1`, descentramientos y montaje. Ensayar normal, 30° y 45° en cuatro orientaciones y giro axial completo, además de agarre real con dedos delante del anillo delantero.
2. Para cada baliza obtener observaciones simultáneas en al menos dos cámaras; reconstruir `P1,P2`, covarianzas y extrapolar `P_tip` con propagación de incertidumbre y calibración mecánica.
3. Calcular residuo de rigidez:

\[
 e_d=\left|\|\widehat P_2-\widehat P_1\|-d\right|.
\]

**Limitación:** `e_d≈0` no demuestra medición correcta: un desplazamiento coherente de ambas posiciones, una calibración global sesgada, intercambio geométricamente plausible o un reflejo pueden preservar distancia.

4. No usar un umbral fijo de 1,5–2 mm como condición universal. Normalizar por varianza prevista a partir de covarianza (`z_d=e_d/σ_d` cuando sea bien definida), complementar con residuo epipolar/reproyección, forma/área/brillo de cada blob, múltiples vistas, dinámica física admisible y visibilidad de cámara. Eliminar la detección o marcar `ambiguous` si contradicciones no se resuelven.
5. Repetir con oclusión parcial intencional de P1, reflejos especulares y doble detección; medir tasa de falsos aceptados y rechazos correctos.
6. Calibrar la longitud efectiva hasta punta por contactos medidos, estimando desgaste lentamente solo cuando condiciones de observabilidad en Z lo permitan.

**Go H0-B0:** P95 ≤2 mm en punta real bajo orientaciones definidas, con P99, sesgo, máxima desviación, cobertura y tasa `unobservable` reportados; ningún porcentaje de precisión sin especificar observaciones perdidas.

## 8. H0-B1 — Contacto y escritura real con tinta

- Incorporar sensor de contacto físicamente independiente; verificar tolerancia a golpes, rebotes, histéresis, falsos `down/up`, latencia y desgaste.
- Registrar variaciones de la punta al escribir letras, integrales, subíndices, exponentes y curvas; usar materiales compatibles con el tablero físico.
- El sistema óptico puede enviar `Begin/Move/End` y una confianza medida; la **existencia de tinta pigmentada sigue sin comprobarse** hasta H0-D.
- Un evento sin observabilidad suficiente se cancela/reconcilia explícitamente; la predicción visual no debe persistirse como certeza si es ambigua.
- Probar presión real solo si existe un transductor de fuerza y su calibración; no sintetizar presión ni inclinación para hacer pasar el dispositivo por XP-Pen.

## 9. Latencia: definiciones y medición física

Distinguir al menos:

- `T_sensor`: inicio físico de acción/contacto → medición óptica/estimación disponible en el controlador.
- `T_input`: acción física → evento **aceptado por Trazo**; incluye captura, entrega, triangulación, enlace y despachador Qt.
- `T_visual`: acción física → **fotones visibles** en el monitor; incluye composición, sincronismo y escaneo de la pantalla.
- `T_identity`: tiempo hasta identificar sin ambigüedad el instrumento y color cuando se usa codificación temporal.

**No sumar P95 de subsistemas como si el resultado fuera P95 total.** Tomar trazas de eventos extremos a extremo con reloj conocido o instrumentación cruzada, emparejarlas y calcular percentiles sobre **diferencias individuales**. Los relojes monotónicos de dos dispositivos deben correlacionarse mediante pulsos, contador o método calibrado; hora UTC no mide latencia.

**Hipótesis iniciales, no garantías:**
- Si la cámara entrega 120 fps, se puede plantear `T_input` P95 ≤15 ms **solo para un pipeline de captura-lectura-comunicación que lo demuestre**; esta meta es exigente y puede fallar.
- Con IMX296 a 60 fps, el tiempo de espera hasta el siguiente fotograma por sí solo puede rondar **15,8 ms al P95** bajo llegada uniforme; no exigir la misma meta de 15 ms de extremo a extremo en esa ruta.
- `T_visual` se informa con 60/120/144 Hz, compositor, VSync, brillo y ubicación de medición sobre el panel. Un monitor a 60 Hz no impone un único límite universal de 38–50 ms; hay distintas fases y políticas de presentación.

**Método:** usar un interruptor o barrera óptica de referencia para emitir una señal eléctrica al iniciar movimiento/contacto; medir evento recibido y fotodiodo sobre un cambio visible de pantalla con analizador/osciloscopio o cámara de alta velocidad calibrada. Separar los ensayos de latencia del error de escritura geométrica y publicar distribuciones completas.

## 10. Detección de borrado físico: métricas H0-D (solo especificación futura)

No certificar H0-D antes de construirlo. Para imágenes de tinta fina (ejemplo: trazo 2 mm y ~0,417 mm/píxel), IoU sobre píxel exacto puede penalizar desplazamientos subpíxel: usar métricas separadas.

- **Regiones macroscópicas borradas** (por ejemplo ≥30×30 mm): IoU de máscara de región con objetivo exploratorio 0,90–0,95, definiendo protocolo.
- **Tinta fina**: F1 de píxeles/curvas con emparejamiento espacial tolerante (p. ej., 1 mm), precision/recall y distancias de bordes/centerlines. La tolerancia es parte de la métrica y se informa.
- **Falso borrado digital** (tinta que aún existe físicamente): objetivo ≤0,5 % sobre unidades previamente especificadas; prioridad de seguridad de datos.
- **Fantasma residual** (tinta físicamente borrada que continúa digital): objetivo ≤2 % sobre unidades previamente especificadas.
- Ocultación por mano/reflejo: estado `desconocido`, no estado `vacío`. Definir también cobertura y retraso de confirmación tras despejar el área.

No comparar porcentajes sin declarar denominador: píxeles, segmentos, longitud de trazo o eventos son métricas diferentes. Separar clases de tinta, colores, superficie, luz y estado de borrador.

## 11. Escalabilidad a cuatro cámaras y electrónicos de esquina

- Un canal monocromático RAW8 1280×800 a 120 fps genera ~122,9 MB/s; cuatro generan ~491,5 MB/s, sin overhead. Un ROI **real del sensor** 1280×400 a 120 fps genera ~61,4 MB/s por cámara. No confundir el recorte postcaptura con ahorro en CSI.
- Una Pi 5 ofrece dos conexiones de cámara; cuatro esquinas exigen topología nueva. Los cables CSI FFC cortos funcionan en banco, pero no asumir >50 cm sin prueba de integridad.
- **Opción A:** SerDes de cámara industrial por coaxial/par trenzado hacia procesador central. **Opción B:** nodos con cámara y procesador local en esquina, transmitiendo coordenadas y covarianzas mediante Ethernet/CAN-FD/RS-485 según volumen y tiempo.
- Los nodos locales **no son gratis**: necesitan un receptor CSI-2/ISP o lógica adecuada, memoria, sincronización de reloj, software, térmica, alimentación y capacidad suficiente para localizar centroides al FPS requerido. No seleccionar un RP2350 para recibir por sí solo vídeo MIPI de altas tasas sin una arquitectura verificable.
- El pulso común de disparo no sincroniza automáticamente los timestamps ni los relojes locales; compartir contador de ciclos, medir demoras de enlace y verificar skew entre exposiciones. Documentar topología física y seguridad eléctrica.
- Elegir A o B **por BOM real, pruebas de latencia, consumo, térmica, mantenimiento y soporte**, no declarar que nodos son siempre más baratos que SerDes.

## 12. Formato de datos y estadística reproducible

Configurar archivos `manifest.json` por corrida (SKU, PCB, lente, filtrado IR, firmware, sistema, driver, modo, ROI, voltaje, ubicación de cámaras, temperatura, intensidad IR, patrón y calibración), junto con CSV/Parquet de observaciones:

```
run_id,phase,trial_id,trigger_id,host_monotonic_ns,physical_reference_ns,
camera_id,frame_id,exposure_us,roi_x,roi_y,roi_w,roi_h,
beacon_id,centroid_x_px,centroid_y_px,cov_xx_px2,cov_xy_px2,cov_yy_px2,
blob_area_px,peak_value,saturated,occluded,quality_score,
world_x_mm,world_y_mm,world_z_mm,tip_x_mm,tip_y_mm,tip_z_mm,
contact_state,identity_state,calibration_id,visible_cameras,
reprojection_error_px,rigid_residual_mm,condition_number,
ground_truth_x_mm,ground_truth_y_mm,ground_truth_z_mm,
exposure_phase_us,frame_dropped,latency_input_ms,latency_visual_ms
```

**Estadística:** error por punto/pose/sesión, sesgo y varianza; P50/P95/P99; máximo; cobertura, disponibilidad y falsos aceptados; intervalo de confianza mediante remuestreo de unidades independientes (no tratar 10.000 fotogramas autocorrelacionados como 10.000 experimentos). Gráficos de mapas de error, velocidad, inclinación, distancia a esquina, fase, temperatura y desgaste.

**Ensayos mínimos independientes:** ≥9×7 poses estáticas por calibración en H0-A; 3 montajes independientes; al menos 5 condiciones de inclinación/agarre para H0-B; bloques dinámicos con referencia objetiva, pruebas de oclusión/reflejo y reinicio. Ampliar antes de certificar P95 en toda el área.

## 13. Puertas Go / Conditional Go / No-Go

| Puerta | Go experimental | Conditional Go | No-Go / no verificado |
|---|---|---|---|
| **H0-A0 captura/sync** | Desfase óptico estimado con incertidumbre conocida; frames pareados y FPS estables | FPS inferiores pero compatibles con geometría estática | No se conocen instantes efectivos de exposición o no hay trigger documentado |
| **H0-A1 geometría** | Calibración volumétrica reproducible y validación independiente | Sesgos corregibles de lente/soporte | Extrínsecos inestables / región casi no observable |
| **H0-A2 una baliza** | P95 ≤2 mm en región declarada, con tasa de observación suficiente | Sólo estático o determinadas zonas | Falsos puntos persistentes o descontrol de oclusiones |
| **H0-B0 dos balizas** | Punta real P95 ≤2 mm en poses declaradas, con sesgo y cobertura medidos | Fallas de geometría del difusor reparables | Sesgos >umbral o confianza irrepresentable |
| **H0-B1 contacto** | Estado de contacto medido y tinta provisional consistente | Rebotes/filtros corregibles | Trazos falsos recurrentes bajo uso natural |
| **Alta tasa posterior** | ≥120 Hz **efectivos** con sincronía y latencia medidas en ruta seleccionada | 60 fps válido para geometría, no producto | Supuesto de 120 fps solo por ficha técnica |

No presentar «cero falsos positivos» en un bloque corto como garantía universal: indicar duración, número de gestos, intervalo de confianza y condiciones.

## 14. Alcance y próximos pasos explícitos

1. Solicitar fichas y fotos del **SKU exacto** (cámara, lente, filtro IR, acceso a disparo, modo de sensor y driver). Si se elige IMX296, asegurar compatibilidad óptica @850 nm y FOV, y aceptar intervención necesaria para XTR; si se elige OV9281, validar una unidad primero.
2. Ejecutar medición eléctrica y óptica de sincronismo H0-A0; documentar instrumentos disponibles y limitación cuando no exista equipo para medir microsegundos.
3. Calibrar con volumen H0-A1; probar una baliza con errores independientes H0-A2.
4. Solo después construir doble baliza y contacto H0-B0/B1.
5. Guardar resultados, logs y diagramas; no alterar el repositorio Trazo ni declarar aprobada una fase sin test físico real. Cuando existan mediciones de ingeniería, crear adaptador en `src/input/`, manteniendo el contrato `Document`/`DocumentChange`.

## 15. Enmienda v0.2.1 — seis controles obligatorios antes de H0-A0

### 15.1 Holgura mecánica de la baliza frontal (H0-B0)

Definir `h1` como distancia axial desde la punta de tinta hasta el centro del anillo y `R` como radio exterior de su sección. Para la inclinación máxima `φ` respecto de la normal y holgura `c`, si la geometría es circular y la punta está en contacto:

\[
 z_{\min}=h_1\cos\phi-R\sin\phi\ge c
 \Longrightarrow h_1\ge R\tan\phi+\frac{c}{\cos\phi}.
\]

Con `R=6 mm`, `φ=45°`, `c=2 mm`, obtener `h1≥8,83 mm`; con `R=7 mm`, `h1≥9,83 mm`. **H0-B no aprueba** si el anillo puede levantar la punta, rozar el tablero o introducir apoyo secundario. Probar inclinaciones azimutales y compresión real; verificar geometría mediante prototipo impreso en 3D sin electrónica, antes de diseñar LEDs y difusor.

En la extrapolación, si `α=h1/d`:

\[
\mathbf e_{tip}=\mathbf e_1+\alpha(\mathbf e_1-\mathbf e_2),\qquad
\Sigma_{tip}=A\Sigma_{12}A^\top,\quad A=[(1+\alpha)I\ -\alpha I].
\]

Los sesgos comunes no desaparecen: si `e1≈e2`, pasan al estimador de la punta sin amplificación, pero tampoco se corrigen. Con `α=0,12` y errores isotrópicos independientes, el factor de desviación estándar es aproximadamente `1,126`; **no extrapolarlo** a errores correlacionados u oclusiones.

### 15.2 Ruta IMX296 visible y elección de canal RAW

Para ensayos de geometría con la cámara oficial Raspberry Pi GS **mantener intacto el filtro IR integrado** y usar una baliza visible compatible con la sensibilidad del sensor. El fabricante confirma que la cámara oficial usa un sensor **a color** `IMX296LQR-C`, RAW10, 1456×1088 a hasta 60 fps. No asumir un mosaico CFA sin comprobar el formato RAW del controlador; documentar patrón real y si se usan datos RAW o demosaiced. Un LED verde cerca de 525 nm es candidato práctico, no una calibración fotométrica implícita. Controlar exposición, balance, saturación, brillo en píxeles verdes y errores periódicos subpíxel.

Para la ruta IR 850 nm no asumir que basta con retirar el filtro del sensor: verificar también filtros dentro de la **lente**, su curva espectral, el foco y la transmisión. No se autoriza retirar CM500 ni modificar R11 sin decisión y competencia de soldadura explícitas.

### 15.3 Calibración con óptica final, verdad terreno y soporte del patrón

- Conservar misma lente, filtro, longitud de onda representativa, apertura y foco bloqueado entre calibración y medición. Si se cambia uno, repetir o justificar cuantitativamente la calibración.
- Un patrón ChArUco impreso en toner negro puede resultar adecuado para IR cercano, pero **verificar contraste a 850 nm con el conjunto óptico real** antes de suponerlo. No extrapolar de su aspecto visible.
- Registrar espesor `pattern_substrate_thickness_mm`, planitud, medición independiente y desplazamiento real entre superficie del patrón y `Z=0`. No identificar la cara impresa con el plano físico del tablero si está montada sobre espuma/vidrio/acrílico.
- Calibrar en varias profundidades y orientaciones del volumen 3D; utilizar otro conjunto de poses fuera de la calibración para validar.

### 15.4 Sincronización: sesgo medio vs jitter por fotograma

El barrido intensidad–fase estima el **desfase sistemático** y la respuesta de la exposición. El fotograma a fotograma requiere un procedimiento distinto. Con pulso de ancho `w` y exposición `E>w`, una rampa óptica bien calibrada puede comportarse como un convertidor tiempo–amplitud aproximadamente lineal **solo en una franja temporal de anchura `w`**:

\[
\sigma_t\approx\frac{w\,\sigma_I}{I_{plateau}}
\]

si el brillo es lineal, estable y no saturado. Un pulso de `w=30 µs` **no puede cuantificar un outlier de `350 µs`**: el fotograma estará en meseta o sin señal y el resultado quedará censurado. Por tanto:

1. Medir la curva intensidad/fase en todo el intervalo y sus diferencias de cámara.
2. Para jitter pequeño usar flanco lineal con `w` y SNR conocidos; cuantificar la incertidumbre y declarar saturaciones/censuras.
3. **En paralelo**, usar un patrón óptico no periódico de fases repartidas en al menos ±0,5 ms o instrumentación eléctrica/fotodiodos para detectar desviaciones grandes y pérdidas de ciclo. Exigir identificación única de disparos.
4. Estimar P95 de `|Δt|` solo si los eventos fuera de rango se han identificado y acotado. Registrar fotogramas no emparejados, no excluirlos silenciosamente.

### 15.5 ROI vertical desplazado

Con un sensor completo 1280×800, lente rectilínea HFOV ≈100° y `f≈537 px`, un recorte 1280×400 que abarque coordenadas verticales aproximadas `[-40,+360] px` respecto del centro óptico cubre elevaciones desde `atan(-40/537)≈-4,3°` hasta `atan(360/537)≈33,8°`. Esto puede favorecer las balizas elevadas frente a un ROI centrado; **solo es válido si el controlador permite fijar el desplazamiento de recorte dentro del sensor**. Verificar en modo RAW los parámetros `left/top/width/height` efectivos, FPS y número de filas realmente leídas. Incluir el desplazamiento real del centro óptico, distorsión y si la lente alcanza enfoque y campo útil a corto alcance. Un recorte software no mejora el tiempo de lectura.

### 15.6 Datos, estadística y falsas garantías de precisión

Mantener un archivo de configuración por corrida `manifest.json` (sin identificadores personales). Sustituir el CSV monolítico por dos conjuntos **Parquet o CSV** enlazables mediante `(run_id,trigger_id)` y claves de baliza/cámara; Parquet se prefiere para análisis a escala, sin impedir pruebas iniciales sencillas.

- **`obs_2d`**: una fila por `run_id,trigger_id,camera_id,blob_id` y medidas `(centroid_x,centroid_y,cov_xx,cov_xy,cov_yy,area,peak,saturation,occlusion_score,exposure,raw_format,host_timestamp,quality)`.
- **`recon_3d`**: una fila por `(run_id,trigger_id,tracked_object_id)` con `P1,P2,Ptip`, seis entradas independientes de covarianza 3×3 de `Ptip`, covarianza/condicionamiento de la triangulación, `rigid_residual`, `sigma_d`, `z_d` cuando defina, máscara de observaciones, contacto y verdad terreno con incertidumbre. No mezclar marcadores distintos en un registro.
- **`manifest.json`**: agregar `sensor_sku`, `pcb_rev`, `lens_sku`, `lens_ir_cut`, `optical_wavelength_nm`, `raw_cfa_pattern`, `calibration_focal_lock`, `pattern_substrate_thickness_mm`, `pattern_ir_contrast_test`, `roi_is_sensor_native`, `roi_origin_x/y`, `driver_commit`, `firmware_build`, `trigger_pulse_level`, `exposure_latency_method`.

Con **n=63 poses independientes**, el máximo observado es un límite superior no paramétrico del percentil poblacional 95 con confianza `1−0,95^63≈96,05 %` (método de Wilks) **si son muestras i.i.d. de la distribución objetivo**; no se transfiere esta garantía a una malla fija de puntos ni a datos autocorrelacionados sin una hipótesis de muestreo defendible. Tres sesiones de remontaje son una **evaluación piloto**, demasiado pocas para confiar en un bootstrap jerárquico de variación entre remontajes. Informar por separado mapas de sesgo espacial y jitter intra-pose; aumentar las sesiones independientes y variar las posiciones de validación antes de declarar P95 global de producto.

### 15.7 Gate de compra del primer SKU (no comprar dos de entrada)

**NO-GO** si falta confirmación documental del disparo hardware en **la revisión exacta**, si el filtro de sensor o lente bloquea la longitud de onda seleccionada, si la óptica no puede cubrir el volumen requerible, si la interfaz/driver de Pi 5 no está demostrada o si no se pueden obtener imágenes RAW y controles manuales para diagnóstico. **GO condicionado** para IMX296 visible a 60 fps, únicamente para geometría, si tiene lente gran angular compatible y si se acepta la preparación física necesaria para sincronización. **GO condicionado** para un OV9281 NoIR solo si el fabricante aporta evidencia de `FSIN/XVS`, disparo efectivo, modo de recorte y rendimiento de esa **placa/SKU**. No interpretar pruebas de captura libre como prueba de disparo externo.

Referencias oficiales adicionales para validar SKUs:
- <https://www.raspberrypi.com/products/gscam/> (IMX296LQR-C, RAW10, color, 60 fps)
- <https://docs.arducam.com/Raspberry-Pi-Camera/Global-Shutter-Camera/external-trigger/> (revisión, tensión y disparo)
- <https://docs.arducam.com/Raspberry-Pi-Camera/Multi-Camera-CamArray/> (B0266 y velocidades documentadas por modo)
- <https://www.arducam.com/blog/doc/m12_lens_kit_2.pdf> (algunas lentes M12 incluyen filtro IR 650 nm)

## 16. Preguntas técnicas para solicitar al fabricante (copiar con SKU y revisión)

1. ¿Cuál es el SKU de venta exacto, la revisión de PCB, los números de pieza del sensor, lente y placa adaptadora? Adjuntar fotos de ambas caras y enlaces a las hojas técnicas aplicables.
2. ¿El **módulo entregado** soporta disparo externo con Raspberry Pi 5 y el driver/libcamera exactos? Indicar pin físico FSIN/XTR/XVS, nivel, polaridad, ancho mínimo, forma de conexión y prueba publicada o vídeo verificable.
3. ¿Qué modos de resolución/ROI y tasas **recibidas realmente** soporta bajo trigger externo? En especial 1280×400 ≥120 fps con ROI dentro del **sensor**; enviar salida de `v4l2-ctl --list-ctrls`, `--list-formats-ext` y log con tasa real durante al menos 60 segundos, si aplica.
4. ¿Puede desactivar AGC/AWB, fijar exposición de 200–500 µs, recibir RAW sin demosaicing y conocer `frame_id`/timestamps? ¿Cómo se emparejan dos cámaras sincronizadas?
5. ¿Cuál es la sensibilidad del **conjunto sensor+lente+filtros** a 850 nm? Indicar todo filtro IR-cut integrado en módulo o lente y si existen opciones NoIR garantizadas en el SKU suministrado.
6. ¿Qué lente concreta garantiza HFOV aproximadamente 95–105° con cobertura vertical adecuada sobre **ese tamaño de sensor**, distancia mínima de enfoque compatible, distorsión caracterizada y posibilidad de bloqueo del foco? Documentar sensor/lente juntos, no extrapolar el ángulo desde otro sensor.
7. ¿Funciona en Raspberry Pi OS actual (versión, kernel, overlays) y CSI Pi 5 sin modificaciones no documentadas? Indicar controlador mantenido y compatibilidad de dos cámaras simultáneas.
8. Precio final puesto en Colombia, plazo de entrega, garantía, repuestos, política de devolución por incompatibilidad documentada y posibilidad de comprar **una unidad de evaluación**.


## 17. Fuentes consultables (verificar vigencia y revisión)

- Raspberry Pi, Global Shutter Camera, XTR, 1,8 V, R11 y filtro IR: <https://www.raspberrypi.com/documentation/accessories/global-shutter-camera.html>
- Raspberry Pi, ficha comercial GS Camera, hasta 1456×1088 @60 Hz: <https://www.raspberrypi.com/products/gscam/>
- Raspberry Pi, cámaras múltiples/CSI/libcamera: <https://www.raspberrypi.com/documentation/accessories/camera-software.html>
- Arducam, OV9281 con filtro IR integrado (un SKU): <https://www.arducam.com/mini-ov9281-mono-global-shutter-for-pi.html>
- Arducam, OV9281 sin filtro IR (otro módulo): <https://www.arducam.com/ov9281-mipi-1mp-monochrome-global-shutter-camera-module-m12-mount-lens-raspberry-pi.html>
- Arducam, disparo externo y modos según variante: <https://docs.arducam.com/UVC-Camera/Appilcation-Note/External-Trigger-Mode/OV9281-Global-Shutter/>
- Raspberry Pi, reporte técnico sobre OV9281 con trigger: <https://forums.raspberrypi.com/viewtopic.php?t=396655>
- OpenCV, calibración de cámaras: <https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html>
- Repositorio Trazo: <https://github.com/DuvanMontoya/Trazo> (privado; no modificado).
