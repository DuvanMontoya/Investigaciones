from pathlib import Path
import importlib.util, math, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether, HRFlowable, CondPageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

P=Path(__file__).resolve().parent
N='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
pdfmetrics.registerFont(TTFont('DejaVuSans',N))
pdfmetrics.registerFont(TTFont('DejaVuSans-Bold',B))
link='https://doi.org/'

sty={}
sty['title']=ParagraphStyle('T',fontName='DejaVuSans-Bold',fontSize=19,leading=25,spaceAfter=12,textColor=colors.HexColor('#14212d'))
sty['subtitle']=ParagraphStyle('Sub',fontName='DejaVuSans',fontSize=10.0,leading=15,spaceAfter=12,textColor=colors.HexColor('#3c4856'))
sty['h1']=ParagraphStyle('H1',fontName='DejaVuSans-Bold',fontSize=13,leading=18,spaceBefore=10,spaceAfter=8,textColor=colors.HexColor('#152631'))
sty['h2']=ParagraphStyle('H2',fontName='DejaVuSans-Bold',fontSize=10,leading=15,spaceBefore=8,spaceAfter=6,textColor=colors.HexColor('#152631'))
sty['p']=ParagraphStyle('P',fontName='DejaVuSans',fontSize=9.0,leading=14,spaceAfter=8)
sty['small']=ParagraphStyle('S',fontName='DejaVuSans',fontSize=7.8,leading=11.9,spaceAfter=6)
sty['caption']=ParagraphStyle('C',fontName='DejaVuSans',fontSize=7.7,leading=11.2,spaceAfter=10,textColor=colors.HexColor('#414b55'))
sty['code']=ParagraphStyle('code',fontName='DejaVuSans',fontSize=8.6,leading=14,spaceAfter=8,leftIndent=9)

E=[]
def text(s,which='p'):E.append(Paragraph(s,sty[which]))
def h(s):text(s,'h1')
def h2(s):text(s,'h2')
def table(headers,rows,widths=None):
    d=[[Paragraph(str(v),sty['small']) for v in headers]]+[[Paragraph(str(v),sty['small']) for v in row] for row in rows]
    t=Table(d,colWidths=widths,hAlign='LEFT',repeatRows=1)
    t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,0),.8,colors.HexColor('#3c4856')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#d2d6dc')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),5)]))
    E.append(t);E.append(Spacer(1,10))
def fig(filename,caption,width=15.9):
    from PIL import Image as PILImage
    im=PILImage.open(P/filename)
    w,h0=im.size;hh=width*h0/w
    E.append(Image(str(P/filename),width=width*cm,height=hh*cm))
    text(caption,'caption')
def new():E.append(PageBreak())

h('Reanálisis de los experimentos de Galileo')
text('Funciones alternativas, datos históricos y validación predictiva de mediciones modernas','subtitle')
text('<b>Fecha:</b> 27 de octubre de 2026. <b>Estado:</b> exploración reproducible, no descubrimiento confirmado. <b>Idioma:</b> español.','small')
E.append(HRFlowable(width='100%',thickness=1,color=colors.HexColor('#9ca3af'),spaceAfter=14))
h2('Resumen de resultados')
text('Se analizaron dos experimentos históricos atribuidos a Galileo (12 observaciones en total), un estudio de 2026 con 159 registros de posición-tiempo de dos esferas y otro estudio de 2026 que publica tres tiempos medios de sensores ópticos. Los 10 registros de origen t = 0 fijados por convención se excluyeron del ajuste: quedaron 149 observaciones modernas.')
text('<b>Hallazgo 1:</b> la ley de tiempo cuadrático mantiene un desempeño predictivo competitivo en el experimento moderno, frente a potencias, coseno hiperbólico y resistencia lineal. Los exponentes estimados son 2,006 (béisbol) y 2,169 (ping-pong), compatibles con 2 en intervalos bootstrap agrupados por ensayo.')
text('<b>Hallazgo 2:</b> para las mediciones históricas en las que una bola abandona una rampa sin tramo horizontal, una fórmula geométrica racional mejora decisivamente la predicción frente a D = c·√H. La mejora no contradice Galileo: describe una geometría experimental diferente y ya fue estudiada en la literatura estadística.')
text('<b>Hallazgo 3:</b> tres medias temporales publicadas por Satta y colaboradores (septiembre de 2026) parecen incompatibles con s ∝ t² si se interpretan como tiempos acumulados desde el reposo. Puede tratarse de una definición de intervalos distinta o un problema de análisis/documentación; no demuestra una anomalía mecánica.')
h2('Pregunta de investigación')
text('¿Existen familias no cuadráticas que mejoren las predicciones fuera de muestra y describan mecanismos físicos medibles —arrastre, rodadura, deslizamiento y geometría de salida— que un modelo ideal de aceleración constante omite? La métrica principal son predicciones de datos retenidos, no el error mínimo sobre las observaciones ya ajustadas.')
h2('Lectura del resultado')
text('No se ha encontrado evidencia suficiente para refutar la cinemática de aceleración constante. Sí se han identificado modelos útiles para montajes no ideales y problemas verificables de calidad o interpretación de los datos que merecen investigación adicional.')

new()
h('1. Datos y procedencia')
h2('1.1. Mediciones históricas (12 datos)')
text('Dickey y Arnold (1995) recopilaron dos series atribuidas a Galileo: siete puntos con lanzamiento directo desde una rampa inclinada y cinco puntos tras pasar por una plataforma horizontal. Las variables son la altura de liberación H y el alcance horizontal D, ambas en “punti”. No se midió directamente el tiempo durante el descenso en estas tablas.')
table(['Montaje','N','H observadas (punti)','Interpretación'],[
 ('Rampa sin plataforma','7','100, 200, 300, 450, 600, 800, 1000','La componente vertical de salida no es nula'),
 ('Rampa + plataforma','5','300, 600, 800, 828, 1000','La bola sale aproximadamente horizontal')
],[3.65*cm,1*cm,5.2*cm,6.5*cm])
h2('1.2. Videoanálisis contemporáneo (2026)')
text('Sharma, DeMairo y Liddawi (2026) describen una rampa de 90 pulgadas (2,286 m) e inclinación declarada de 24°, cinco ensayos por tipo de pelota y extracción mediante Tracker de videos de 60 cuadros/s. Se recuperó su archivo abierto de mediciones para reproducir la comparación: 80 registros de béisbol y 79 de ping-pong, incluyendo diez puntos de origen fijados como t = 0.')
text('La posición está fijada por marcas espaciadas 6 pulgadas, mientras que la variable observada es el tiempo. Por ello se ajusta t(x) y se minimiza el error en segundos; ajustar x(t) sin considerar la incertidumbre temporal respondería a otro modelo de error.')
h2('1.3. Auditoría de calidad')
text('En ping-pong hay ocho intervalos con tiempo registrado menor al de la marca anterior dentro del mismo recorrido, un patrón incompatible con un tiempo acumulado correctamente registrado y movimiento descendente continuo. Existe además una medición ausente en 90 pulgadas para el ensayo 1 de ping-pong. Se conservan los datos disponibles sin eliminar selectivamente las observaciones problemáticas; los resultados para ping-pong se consideran preliminares.')
h2('1.4. Temporización óptica (Roma Tre, 2026)')
text('Satta et al. publican promedios de 579, 600 y 606 ms para marcadores identificados como 33, 55 y 77 cm. Sin series crudas accesibles en la publicación examinada, nuestra revisión sobre esos valores es una comprobación de consistencia del reporte, no un reanálisis de sus 100 repeticiones por posición.')

new()
h('2. Hipótesis, ecuaciones y metodología')
h2('Modelo G: aceleración constante')
text('s(t) = (a/2) t²;  t(s) = √(2s/a). Se asume inicio en reposo y desplazamiento cero en t = 0. Se estima una aceleración efectiva a por objeto.')
h2('Modelo D: resistencia proporcional a la velocidad')
text('s″(t) = a₀ − λ s′(t);    s(t) = (a₀/λ²)[λt − 1 + exp(−λt)]. El parámetro λ ≥ 0 caracteriza una resistencia lineal efectiva. Para λ → 0 recuperamos Galileo.')
h2('Modelo H: coseno hiperbólico')
text('s(t) = (a₀/k²)[cosh(kt) − 1]. Esta familia aproxima s = a₀t²/2 cuando k → 0; en ella la aceleración <i>crece</i> con t. Se usa como alternativa fenomenológica, no como ley física justificada en una rampa uniforme.')
h2('Modelo P: potencia libre')
text('t(s) = c s^q, equivalente a s ∝ t^p, con p = 1/q. Si p difiere de 2, esa diferencia puede indicar un transitorio, un origen temporal incorrecto o fuerzas adicionales; la potencia por sí sola no identifica la causa.')
h2('Otros modelos')
text('Se incorporan un desfase temporal τ en el registro y un modelo combinado de resistencia + desfase. τ corrige errores de sincronización del reloj y no debe confundirse con movimiento físico previo a t = 0.')
h2('Validación')
text('En cada una de las cinco particiones, un ensayo entero se deja fuera, se ajusta sobre los otros cuatro y se calcula el error cuadrático medio de los tiempos retenidos (RMSE-CV). En otra prueba, se ajusta usando distancias de 6 a 60 pulgadas y se pronostican las distancias de 66 a 90 pulgadas. Los intervalos exploratorios del exponente se obtienen con 1.000 remuestreos bootstrap de los cinco ensayos, no de observaciones individuales.')
text('En los datos históricos se utiliza validación dejando fuera una de las 5 o 7 alturas completas. Solo se comparan modelos sobre el mismo montaje. Las predicciones extrapoladas fuera del intervalo de observación nunca se equiparan a una nueva verificación física.')

new()
h('3. Experimentos históricos: mejora cuantitativa')
h2('3.1. Después de una plataforma horizontal')
text('El modelo físico se reduce a D(H) = C√H. La estimación reproduce el valor C = 47,086 publicado en 1995. Las potencias de exponente libre y el intercepto adicional no mejoran la capacidad de predicción por validación leave-one-out.')
table(['Modelo','Error de ajuste (punti)','Error CV (punti)'],[
('D = C√H','13,76','16,92'),('D = α√H + β','12,85','23,27'),('D = C H^p','13,00','22,08')
],[5.1*cm,5.1*cm,5.7*cm])
fig('galileo_historico_plataforma.png','Datos históricos con plataforma. Una curva físicamente simple generaliza mejor que las alternativas con parámetros adicionales.',14.6)

new()
h('4. El modelo racional de la rampa sin plataforma')
text('Cuando la esfera abandona la rampa sin transición horizontal, la velocidad de salida tiene componente vertical hacia abajo. Eliminando el tiempo de vuelo de las ecuaciones del proyectil y usando v² proporcional a la altura de liberación, se obtiene una relación de la forma:')
text('<b>H = A·D² / (1 − B·D)</b>, con A &gt; 0 y B &gt; 0. Aquí B puede interpretarse geométricamente como tan(θ)/h₀ bajo los supuestos del montaje, con h₀ la altura del borde de salida sobre el suelo. La distancia límite extrapolada es 1/B.','code')
text('Esta expresión de dos parámetros, estudiada anteriormente en el análisis estadístico de los experimentos de Galileo, conserva la cinemática clásica; no requiere una aceleración variable ni nuevas fuerzas.')
table(['Modelo','Error ajuste (punti)','Error CV (punti)'],[
('D = C√H','43,72','51,92'),('D = α√H + β','13,26','21,52'),('D = C H^p','7,89','12,18'),('Rampa geométrica racional','2,18','3,15')
],[6.1*cm,4.6*cm,5.2*cm])
fig('galileo_historico_rampa.png','La curva racional capta la geometría del lanzamiento sin plataforma. Estimamos B = 0,00112648 por punto y una distancia límite matemática de aproximadamente 888 punti.',14.9)

new()
h('5. Datos modernos: resultados cuantitativos')
text('Errores en milisegundos: CV = ensayo completo retenido; extensión = predicción a 66–90 pulgadas después de ajustar solo hasta 60 pulgadas. Valores redondeados a una décima.')
table(['Modelo','Béisbol CV','Ping-pong CV','Béisbol extensión'],[
('Galileo','62,3','136,5','29,1'),('Galileo + desfase','61,8','138,7','55,4'),('Potencia libre','62,4','138,5','46,7'),('Arrastre lineal','62,3','136,6','29,1'),('Cosh','62,3','138,2','29,1'),('Arrastre + desfase','53,6','139,3','190,7')
],[6.5*cm,3.25*cm,3.4*cm,3.3*cm])
text('El modelo de tres parámetros reduce el RMSE-CV de béisbol en aproximadamente un 14 %, pero su extrapolación espacial resulta cerca de 6,6 veces peor que la de Galileo. Por tanto, no constituye todavía una ley mejor. En ping-pong, las alternativas no superan sustancialmente el modelo de Galileo en CV entre ensayos.')
text('Potencias estimadas: béisbol p = 2,006 (IC bootstrap por ensayo 95 %: 1,978–2,032); ping-pong p = 2,169 (1,957–2,449). Ambos intervalos comprenden p = 2. El intervalo de ping-pong no captura posibles errores sistemáticos de rastreo.')
fig('galileo_2026_ajustes_beisbol.png','Recorridos de béisbol y ajustes. La predicción ideal de esfera maciza con inclinación declarada de 24° queda muy por debajo de los tiempos medidos, un problema de calibración o dinámica del montaje aún sin resolver.',14.9)

new()
h('6. Incertidumbre física e inconsistencia experimental')
fig('galileo_2026_ajustes_pingpong.png','Datos de ping-pong. La dispersión observada y los ocho intervalos temporalmente no monótonos limitan la interpretación física de un exponente superior a dos.',14.9)
h2('Inclinación declarada y aceleración')
text('Si se idealiza una esfera maciza rodando sin deslizar sobre un plano uniforme de 24°, se predice a = (5/7)·g·sin(24°) ≈ 2,85 m/s². Nuestros ajustes de Galileo dan aceleraciones efectivas ≈ 0,896 m/s² (béisbol) y ≈ 0,807 m/s² (ping-pong). Son valores muy distintos; los efectos de canal, geometría de contacto, sincronización, deslizamiento, rozamiento o calibración deben cuantificarse antes de concluir que hay nueva dinámica.')
text('Una pelota de ping-pong no es una esfera maciza homogénea: modelarla con I = (2/5)mR² es una aproximación físicamente cuestionable. Tampoco se debe afirmar que las pequeñas desviaciones de una parábola son evidencia de una fuerza desconocida.')
h2('Diferencia con los promedios publicados en el artículo')
text('El archivo de 2026 arroja, para la marca final de 90 pulgadas, medias de 2,2458 s (béisbol, cinco registros) y 2,3675 s (ping-pong, cuatro registros no vacíos). El manuscrito informa 2,221 s y 2,332 s. La discrepancia exige verificar versiones, reglas de selección de observaciones y definición del tiempo inicial; no implica manipulación ni invalida por sí sola el artículo.')

new()
h('7. Comprobación independiente: Roma Tre (2026)')
text('El estudio de Satta y colaboradores publica los siguientes pares: 33 cm/579 ms; 55 cm/600 ms; 77 cm/606 ms. Si t es tiempo acumulado desde reposo hasta cada distancia, las aceleraciones aparentes calculadas mediante 2s/t² son: 1,969; 3,056; 4,193 m/s². No son constantes dentro de la precisión temporal reportada.')
text('La propia figura del artículo dibuja un ajuste con intercepto cercano a −3,878 m al representar s frente a t². Ese intercepto no corresponde a una esfera partiendo del origen; además, R² ≈ 0,909 con tres promedios no es una verificación fuerte de proporcionalidad estricta.')
fig('galileo_rome_tre_auditoria.png','Auditoría condicional de tres promedios publicados. Antes de interpretar el resultado físicamente hay que confirmar si cada duración se mide desde el mismo instante de liberación o sobre diferentes tramos.',14.7)
text('<b>Alcance:</b> se detecta una posible inconsistencia de documentación, sincronización o inferencia estadística en el artículo. Los valores agregados no permiten decidir la causa; no hay base para declarar refutada la ley de Galileo.')

new()
h('8. Protocolo de investigación para buscar una mejora real')
text('<b>Objetivo principal:</b> detectar desviaciones repetibles y físicamente interpretables de s(t) = a·t²/2 a una precisión superior a las incertidumbres de liberación y de rastreo.')
text('<b>Diseño:</b> rampa rígida, ángulos documentados con inclinómetro independiente (por ejemplo 3°, 6°, 9°, 12°), varios materiales y radios de esferas, superficies intercambiables; liberación electromagnética sin impulso; cinco o más barreras ópticas sincronizadas o video calibrado de alta frecuencia; registro de video crudo, tiempos y posición en formatos abiertos.')
text('<b>Variables de control:</b> inercia I/(mR²), ancho del canal, radio de contacto efectivo, rugosidad, deslizamiento, densidad del aire, temperatura, ángulo local, curvatura y repetibilidad del sensor. El rozamiento estático puede habilitar la rodadura sin disipación ideal; la resistencia a la rodadura y el arrastre sí pueden generar pérdidas.')
text('<b>Análisis registrado antes de medir:</b> modelos Galileo, Galileo con desfase, arrastre lineal, resistencia cuadrática, contacto de rodadura y modelo flexible regularizado. Validación bloqueada por sesión, objeto y ángulo; predicciones sobre ángulos y distancias nunca vistos; bootstrap agrupado y análisis de residuos. Exigir mejora replicada en instrumentos y montajes independientes, con intervalos de incertidumbre que no admitan que la ventaja sea cero.')
text('<b>Regla para afirmar física nueva:</b> primero descartar errores de medición y todas las fuerzas clásicas plausibles. Ninguna familia de funciones no cuadráticas, por sí sola, es evidencia de una revisión de las leyes de la mecánica.')
h2('Archivos de reproducibilidad incluidos')
text('Se entrega el código fuente analisis_galileo_reproducible.py, la transcripción normalizada de datos modernos, la transcripción histórica, los modelos y validaciones, la auditoría de monotonicidad, los registros bootstrap y los gráficos. Todos los números del informe proceden de las observaciones publicadas, sin datos sintéticos.')

new()
h('Referencias y fuentes originales')
refs=[
('[1] David A. Dickey y J. Tim Arnold (1995). Teaching Statistics with Data of Historic Significance: Galileo’s Gravity and Motion Experiments. Journal of Statistics Education, 3(1).','https://jse.amstat.org/v3n1/datasets.dickey.html'),
('[2] Ishaan Sharma, Blaise DeMairo y Alexander Liddawi (2026). Analyzing Galileo’s distance-time relationship for rolling motion on an inclined plane. Journal of Science & Engineering, 2(2).','https://doi.org/10.64804/yzsmqz88'),
('[3] Datos y código de Sharma et al. (2026). Repositorio original de GitHub.','https://github.com/devangel77b/427bdemairo-lab1/tree/main/figures'),
('[4] Giorgia Satta et al. (2026). Time measurement and uncertainty in Galileo’s inclined plane: From water clocks to electronic timing. Acta IMEKO, 15(3).','https://doi.org/10.21014/actaimeko.v15i3.2316'),
('[5] S. Straulino (2008). Reconstruction of Galileo Galilei’s experiment: the inclined plane. Physics Education, 43, 316–321.','https://doi.org/10.1088/0031-9120/43/3/012'),
('[6] Museo Galileo, Firenze. Inclined plane, inventario 1041 (aparato del siglo XIX, no el instrumento original de Galileo).','https://catalogue.museogalileo.it/object/InclinedPlane.html'),
]
for descr,url in refs:
    text(html.escape(descr),'p')
    text(f'<link href="{url}" color="#235b85">{html.escape(url)}</link>','small')
E.append(Spacer(1,13))
E.append(HRFlowable(width='100%',thickness=.7,color=colors.grey))
text('Declaración de transparencia: este informe es un reanálisis independiente de datos secundarios y de código publicado. No se realizaron experimentos físicos nuevos, ni se verificaron las grabaciones originales. Los resultados no han sido revisados por pares. Las discrepancias de datos se describen sin imputar una causa no demostrada.','small')

file=P/'Informe_investigacion_Galileo_2026.pdf'
def footer(canvas,doc):
    canvas.saveState()
    canvas.setFont('DejaVuSans',7.7)
    canvas.setFillColor(colors.HexColor('#495766'))
    canvas.drawString(1.75*cm,1.1*cm,'Reanálisis de datos galileanos • 27/10/2026')
    canvas.drawRightString(19.2*cm,1.1*cm,f'Página {doc.page}')
    canvas.restoreState()
SimpleDocTemplate(str(file),pagesize=(21*cm,29.7*cm),rightMargin=2.1*cm,leftMargin=2.1*cm,topMargin=1.75*cm,bottomMargin=1.8*cm,title='Reanálisis de los experimentos de Galileo',author='Reanálisis con datos públicos (2026)').build(E,onFirstPage=footer,onLaterPages=footer)
print(file,file.stat().st_size)
