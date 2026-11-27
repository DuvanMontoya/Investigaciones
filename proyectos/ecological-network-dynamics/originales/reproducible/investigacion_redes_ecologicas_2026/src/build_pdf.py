"""Author a compact, visually reviewed Spanish research PDF with ReportLab."""
from pathlib import Path
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
import json
BASE=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/truetype/lato'
pdfmetrics.registerFont(TTFont('Lato',FONT+'/Lato-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Lato-Bold',FONT+'/Lato-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Lato-Italic',FONT+'/Lato-Italic.ttf'))
pdfmetrics.registerFontFamily('Lato',normal='Lato',bold='Lato-Bold',italic='Lato-Italic',boldItalic='Lato-Bold')
NAVY=colors.HexColor('#183044'); TEAL=colors.HexColor('#087e8b'); GREY=colors.HexColor('#526276'); LIGHT=colors.HexColor('#f0f5f7'); BLUEGREY=colors.HexColor('#e4eef2'); RED=colors.HexColor('#9a2933')
W,H=A4
styles={
 'eyebrow':ParagraphStyle('eyebrow',fontName='Lato-Bold',fontSize=9.2,leading=13,textColor=TEAL,spaceAfter=8),
 'title':ParagraphStyle('title',fontName='Lato-Bold',fontSize=23,leading=29,textColor=NAVY,spaceAfter=12),
 'h1':ParagraphStyle('h1',fontName='Lato-Bold',fontSize=16,leading=20,textColor=NAVY,spaceAfter=9,spaceBefore=5),
 'h2':ParagraphStyle('h2',fontName='Lato-Bold',fontSize=11.5,leading=15.5,textColor=TEAL,spaceAfter=7,spaceBefore=8),
 'body':ParagraphStyle('body',fontName='Lato',fontSize=9.3,leading=14.3,textColor=NAVY,spaceAfter=9),
 'sm':ParagraphStyle('sm',fontName='Lato',fontSize=8.2,leading=12.3,textColor=GREY,spaceAfter=7),
 'tiny':ParagraphStyle('tiny',fontName='Lato',fontSize=7.5,leading=10.5,textColor=GREY,spaceAfter=5),
 'table':ParagraphStyle('table',fontName='Lato',fontSize=8,leading=11,textColor=NAVY),
 'thead':ParagraphStyle('thead',fontName='Lato-Bold',fontSize=8.2,leading=11,textColor=colors.white),
 'boldbody':ParagraphStyle('boldbody',fontName='Lato-Bold',fontSize=10.5,leading=15,textColor=NAVY,spaceAfter=10),
 'subtitle':ParagraphStyle('subtitle',fontName='Lato',fontSize=10,leading=15,textColor=GREY,spaceAfter=14)
}
def P(t,style='body'):return Paragraph(t,styles[style])
def title(text):return P(text,'h1')
def h2(text):return P(text,'h2')
def note(text):return P(text,'sm')
def line():return HRFlowable(width='100%',thickness=.6,color=BLUEGREY,spaceBefore=10,spaceAfter=12)
def photo(name,width=489,maxheight=275):
    from PIL import Image as PIL
    p=BASE/'figuras'/name
    w,h=PIL.open(p).size;factor=min(width/w,maxheight/h)
    return Image(str(p),width=w*factor,height=h*factor)
def Tab(rows, widths, header=True):
    cells=[[P(str(v),'thead' if i==0 and header else 'table') for v in row] for i,row in enumerate(rows)]
    t=Table(cells,colWidths=widths,hAlign='LEFT',repeatRows=1 if header else 0)
    cmds=[('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,-1),(-1,-1),.5,BLUEGREY)]
    if header:cmds.extend([('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT])]);
    else:cmds.append(('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,LIGHT]))
    t.setStyle(TableStyle(cmds));return t

def header_footer(canv,doc):
    canv.saveState();canv.setStrokeColor(BLUEGREY);canv.setLineWidth(.6)
    canv.line(17*mm,18*mm,W-17*mm,18*mm)
    canv.setFont('Lato',8);canv.setFillColor(GREY)
    canv.drawString(17*mm,13*mm,'Firma dinámica de redes  •  Estudio exploratorio  •  10 oct 2026')
    canv.drawRightString(W-17*mm,13*mm,str(doc.page))
    canv.restoreState()

pdf=BASE/'informe_cientifico.pdf'
doc=SimpleDocTemplate(str(pdf),pagesize=A4,leftMargin=17*mm,rightMargin=17*mm,topMargin=17*mm,bottomMargin=25*mm,
    title='Firma dinamica de distancias en redes ecologicas reales',author='Estudio computacional reproducible',subject='Benchmark con 54 redes Zurich y 12 redes AquaNet')
flow=[]
# COVER
flow.extend([P('INFORME CIENTÍFICO · VALIDACIÓN EN DATOS REALES','eyebrow'),P('¿Qué aporta la firma dinámica de distancias en redes ecológicas?','title'),
P('Estudio reproducible de 54 redes tróficas urbanas de Zurich y 12 redes acuáticas AquaNet','subtitle'),
line(),P('<b>Resultado principal.</b> La firma dinámica no mejora la predicción de urbanización ni de NO₂, dos variables ambientales observadas. Sí mejora moderadamente varias predicciones de <b>fragmentación simulada</b> sobre las mismas redes, sin demostrar un nuevo tipo de ecosistema ni una ventaja universal.','body'),
photo('comparacion_r2.png',475,230),
P('La gráfica diferencia de forma explícita resultados ambientales observados y un resultado creado por simulación de pérdida de nodos.','sm'),
Tab([['Verificación','Datos verificables'],['Redes tróficas de Zurich','54 sitios; 67 a 116 taxones vivos por red'],['Auditoría de reconstrucción','54/54 conteos exactos de especies y enlaces publicados'],['Control de segunda fuente','12 redes AquaNet; 6 tipos de hábitat'],['Estado científico','Evidencia exploratoria; nueva clase ecológica no demostrada']],[183,305]),
Spacer(1,12),note('Referencias: Perrelet y cols. (2025), DOI 10.1111/ele.70212; repositorio KPerrelet/Urban_food_webs. Redes AquaNet: github.com/davtorre/AquaNet.')])
flow.append(PageBreak())
# 2
flow.extend([P('01 / EL EXPERIMENTO','eyebrow'),title('Cómo transformamos redes alimentarias reales'),
P('Cada red conecta taxones mediante relaciones tróficas. Para medir semejanza estructural, convertimos la red en una matriz de distancias mínimas entre pares de taxones vivos, y aplicamos dos veces el operador de perfiles.'),
Tab([['Elemento','Definición operacional'],['Operador O(D)','Promedio de |D(i,k) − D(j,k)| sobre k distinto de i y j.'],['Etapas','D0 = distancia original; D1 = O(D0); D2 = O(D1).'],['Firma','Media, dispersión, ceros y razón de contracción de D1 y D2, normalizadas por D0.'],['Distancia entre componentes','Se reemplaza infinito por máxima distancia finita más una unidad.'],['Sentido de las flechas','Se pierde al simetrizar: decisión relevante en ecología trófica.']],[145,343]),
Spacer(1,10),h2('Fuentes y reconstrucción fiel'),
P('<b>Zurich:</b> muestras ambientales con presencia de familias detectadas por ADN ambiental. Los enlaces de alimentación locales fueron <b>inferidos</b> filtrando una red regional conocida; no se observaron individualmente todos los eventos de depredación. Se utilizaron 54 sitios de la misma región.'),
P('<b>AquaNet:</b> 12 redes alimentarias GraphML de seis hábitats (dos por hábitat), seleccionadas por una regla fija antes de evaluar resultados. Se excluyeron depósitos no vivientes (ECO=2), se ignoró la dirección de los enlaces y se mantuvo un procedimiento de distancias idéntico.'),
h2('Qué se consideró resultado de validación'),
P('Se compararon regresiones que usan 6 y 11 descriptores clásicos con sus correspondientes versiones que incorporan 6 rasgos dinámicos. Para Zurich se emplearon 5 pliegues y 25 particiones aleatorias fijas. Todos los escalados se ajustaron únicamente dentro del entrenamiento; el parámetro de regularización se fijó en 30.'),
P('<b>Importante:</b> todas las métricas de red y los descriptores dinámicos proceden de la misma estructura observada/inferida; la ganancia sobre una simulación derivada de esa red no equivale a anticipar una pérdida de biodiversidad real.','sm'),
line(),P('<b>Control de integridad:</b> reconstrucción exacta de los 54 recuentos publicados de taxones y enlaces dirigidos. Código del operador contrastado frente a una implementación directa en 480 métricas aleatorias.','sm')])
flow.append(PageBreak())
# 3
flow.extend([P('02 / LO OBSERVADO','eyebrow'),title('Las diferencias entre firmas no predicen mejor la urbanización'),
P('La tabla resume los promedios de R² y error RMSE fuera de muestra. Un R² negativo indica que el modelo resultó peor que predecir una media global simple.'),
Tab([['Variable de salida','Clásicos ampl.','Clásicos + firma'],['Suelo gris alrededor del sitio (R²)','−0,139','−0,190'],['NO₂ ambiental (R²)','+0,069','+0,028'],['Fragmentación simulada, grado inicial (R²)','0,812','0,826'],['Fragmentación simulada, grado inicial (RMSE)','0,0268','0,0258']],[264,112,112]),
Spacer(1,9),P('Como clasificación no supervisada, la firma produjo grupos distintos (ARI frente a partición clásica ≈ 0,032), pero la urbanización media de esos grupos fue semejante. Prueba de permutación sin usar etiquetas al construir los grupos: p ≈ 0,872. <b>Una agrupación diferente no es una nueva categoría ecológica.</b>'),
photo('firmas_y_urbanizacion.png',475,260),
P('La dispersión visible no acredita una separación clara de ambientes urbanos y menos urbanos. Tampoco demuestra que la firma no tenga otras aplicaciones: solamente rechaza una inferencia exagerada para este criterio.','sm'),
h2('Incertidumbre de la primera señal positiva'),
P('Al incorporar la firma a 11 descriptores clásicos para fragmentación por grado inicial, la reducción media del error cuadrático fue 0,000052; intervalo bootstrap 95% por sitio de <b>−0,000017 a +0,000127</b>. El intervalo incluye cero.'),
P('Los intervalos por sitio no corrigen la dependencia espacial entre sitios ni la multiplicidad de exploraciones; deben interpretarse como incertidumbre descriptiva, no prueba confirmatoria.','sm')])
flow.append(PageBreak())
#4
flow.extend([P('03 / MÁS PRUEBAS','eyebrow'),title('Tres formas de retirar especies: la firma aporta una señal topológica'),
P('Repetimos la predicción de fragmentación con tres perturbaciones diferentes sobre los mismos grafos. En cada nivel de eliminación (5%, 10%, 15%, 20%, 25% y 30%) calculamos el componente conectado mayor como fracción del número original de nodos.'),
photo('escenarios_fragmentacion.png',488,235),
Tab([['Simulación (R² CV)','11 clásicas','11 clásicas + firma'],['Grado inicial, sin recalcular','0,812','0,826'],['Grado adaptativo, recalculado','0,848','0,861'],['Pérdida aleatoria, 80 ensayos/sitio','0,829','0,879']],[255,114,119]),
Spacer(1,8),P('<b>Intervalos bootstrap por sitio del incremento en MSE:</b> en eliminación adaptativa, −0,000014 a +0,000096 (incierto). En eliminación aleatoria, +0,000010 a +0,000030 (positivo dentro de este diseño exploratorio).'),
P('<b>Interpretación limitada:</b> se trata de un posible descriptor de susceptibilidad de grafos a eliminaciones de nodos. La robustez ecológica real depende además de energía, dirección de depredación, abundancia, adaptación y umbrales de extinción; ninguno de esos procesos ha sido inferido por esta métrica topológica.'),
h2('Sensibilidad metodológica'),
P('La ventaja para fragmentación simulada mantuvo generalmente el mismo signo con regularización Ridge α=3, 10, 30, 100 y 300. En cambio, para la superficie gris la adición de la firma empeoró el R² en los niveles evaluados.'),
P('Existe abundante literatura previa sobre predicción de robustez de redes mediante conectancia, grados y perturbaciones; la posible originalidad específica de la firma requiere comparación bibliográfica adicional.','sm')])
flow.append(PageBreak())
#5
flow.extend([P('04 / CONTROL INDEPENDIENTE','eyebrow'),title('AquaNet: 12 redes de seis ambientes alimentarios'),
P('La colección AquaNet reúne 173 redes alimentarias de sistemas acuáticos. Examinamos 12 redes reales de ambientes marinos, costeros, golfos, ríos, lagos y pantanos. Se estimó la misma fragilidad estructural simulada por eliminación inicial de los nodos más conectados.'),
photo('aqua_control_independiente.png',475,235),
Tab([['Validación y modelo','Clásicas','Clásicas + firma'],['Dejar fuera una red (R²)','0,363','0,377'],['Dejar fuera un hábitat (R²)','0,384','0,365']],[263,110,115]),
Spacer(1,8),P('<b>Control relevante:</b> al dejar fuera un tipo de hábitat entero, la firma deja de mejorar. Los intervalos de error emparejado incluyen cero y la muestra externa tiene solo 12 redes; no justifica una afirmación de generalización.'),
P('Estos 12 grafos proceden de una fuente diferente y son estructuras alimentarias reales, pero su variable de respuesta volvió a ser una simulación. Aún no se han contrastado contra tiempos de recuperación ecológica, series de biomasa ni registros de extinción medidos en campo.'),
line(),P('Resultado conjunto: la firma evolutiva refleja información sobre organización matemática de los grafos, pero aún no demuestra utilidad predictiva fuera del universo de indicadores derivados de la propia red.','boldbody')])
flow.append(PageBreak())
#6
flow.extend([P('05 / CONCLUSIONES Y APERTURA','eyebrow'),title('Qué hemos logrado y qué todavía no podemos afirmar'),
Tab([['Afirmación','Estado de evidencia'],['La firma distingue estructuras de grafo','Sí, demostración computacional y resultados anteriores de grafos pequeños'],['La firma descubre nuevas clases ecológicas','No: las diferencias halladas no validan nuevas poblaciones ni nuevos biomas'],['Mejora estimaciones de fragmentación topológica','Señal exploratoria positiva, especialmente bajo remoción aleatoria'],['Predice mejor condiciones urbanas observadas','No; empeora frente a 11 métricas clásicas en estos 54 sitios'],['Generaliza entre biomas','No se verificó: AquaNet con hábitat completo fuera la empeora']],[195,293]),
Spacer(1,12),h2('Hipótesis de trabajo que merece investigación'),
P('La evolución de los perfiles de distancias podría medir la redundancia estructural y la susceptibilidad a pérdida de nodos sin simular múltiples ataques. Habría que contrastar esta idea con estimadores espectrales, centralidad, núcleos de grafos y medidas de resiliencia basadas en direcciones y pesos tróficos.'),
h2('Reproducibilidad y auditoría'),
P('Incluyo las tablas derivadas, código Python, controles, nueve salidas JSON/CSV, figuras, cuaderno Jupyter ejecutado y enlaces a los archivos originales mediante identificadores Git SHA. El cuaderno corre offline usando datos derivados; la reextracción completa desde GitHub requiere Internet.'),
P('<b>Estado del código:</b> pruebas unitarias ejecutadas (480 matrices métricas aleatorias); modelos, figuras y cuaderno ejecutados. El descargador de fuentes originales incorpora verificación por SHA y conteos publicados, pero no pudo probarse end-to-end dentro de este entorno por bloqueo de red.'),
h2('Fuentes fundamentales'),
P('Perrelet et al. (2025). <i>Urbanisation Drives the Decoupling, Simplification, and Homogenization of Aquatic and Terrestrial Food Webs.</i> Ecology Letters. doi.org/10.1111/ele.70212','tiny'),
P('Código y datos: github.com/KPerrelet/Urban_food_webs; registro Zenodo: doi.org/10.5281/zenodo.16947003.','tiny'),
P('AquaNet: github.com/davtorre/AquaNet (173 redes GraphML; 12 examinadas).','tiny'),
P('Dunne et al. (2002), DOI 10.1046/j.1461-0248.2002.00354.x; Robustness of rigid and adaptive networks to species loss (2017), DOI 10.1371/journal.pone.0189086.','tiny'),
line(),P('<b>Dictamen:</b> el trabajo merece continuar como investigación metodológica sobre distancias y grafos; no está listo para presentarse como descubrimiento ecológico ni superioridad de clasificación.','boldbody')])
doc.build(flow,onFirstPage=header_footer,onLaterPages=header_footer)
print(pdf)
