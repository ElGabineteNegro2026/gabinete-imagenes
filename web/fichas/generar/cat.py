import json,re
F=json.load(open('frag.json'));F.update(json.load(open('frag2.json')));I=json.load(open('img.json'));P=json.load(open('pag.json'))
T=r'''
50|Carmilla|Joseph Sheridan Le Fanu|Con ilustraciones de «The Dark Blue» (1872)|CS|I|Carmilla (1871-1872)|Almudena Berlanga
52|Otra vuelta de tuerca|Henry James||CS|II|The Turn of the Screw (1898)|Almudena Berlanga
54|El gran dios Pan|Arthur Machen||LA|I|The Great God Pan (1894)|Cristina Lázaro
69|Los sauces y El Wendigo|Algernon Blackwood|Dos relatos de la naturaleza salvaje|LA|II|The Willows (1907) y The Wendigo (1910)|
71|El papel amarillo|Charlotte Perkins Gilman|Y otros relatos inquietantes|CS|III|The Yellow Wall Paper|Raúl Pozo
74|La sombra sobre Innsmouth|H. P. Lovecraft||LA|III|The Shadow Over Innsmouth (1936)|
424|Mareas negras|H. P. Lovecraft|Cinco relatos abisales|LA|IV||Raúl Pozo
432|El Horla|Guy de Maupassant|Y otros cuentos de lo invisible|CS|IV|Le Horla (1887)|Marta Luengo
441|La marca de la bestia|Rudyard Kipling|Los relatos malditos de Kipling|LA|V|The Mark of the Beast (1890)|Luis Gallego
443|El Rey de Amarillo|Robert W. Chambers||LA|VI|The King in Yellow (1895)|Merel Funke
514|Narraciones del abismo|Edgar Allan Poe|Relatos escogidos de horror, locura y muerte|LA|VII||Luis Gallego
572|El libro de las casas encantadas|Poe, Le Fanu, M. R. James, Lovecraft y otros|Dieciocho relatos ilustrados|AA|I||El Gabinete Negro
635|La casa y el cerebro|Edward Bulwer-Lytton||CS|V|The Haunted and the Haunters; or, The House and the Brain (1859)|
637|El horror de Dunwich|H. P. Lovecraft||LA|VIII|The Dunwich Horror|
639|El libro de Eibon|Clark Ashton Smith, Lovecraft, Bloch y Long|Fragmentos de un grimorio imposible|LA|IX||
641|La habitación del Dragón Volador|Joseph Sheridan Le Fanu||CS|VI|The Room in the Dragon Volant (1872)|
644|El hombre de arena|E. T. A. Hoffmann|Y otros relatos de lo siniestro|CS|VII|Der Sandmann|
646|La casa en el confín de la Tierra|William Hope Hodgson||LA|X|The House on the Borderland (1908)|
874|El fantasma de Canterville|Oscar Wilde||CS|VIII|The Canterville Ghost (1887)|
876|El extraño caso del Dr. Jekyll y Mr. Hyde|Robert Louis Stevenson||CS|IX|Strange Case of Dr Jekyll and Mr Hyde (1886)|
878|La leyenda de Sleepy Hollow|Washington Irving|Y otros relatos sobrenaturales|CS|X|The Legend of Sleepy Hollow (1820)|
880|El pueblo blanco|Arthur Machen|Y otros relatos de lo innombrable|LA|XI|The White People (1904)|
882|El caso de Charles Dexter Ward|H. P. Lovecraft||LA|XII|The Case of Charles Dexter Ward|
884|Los perros de Tíndalos|Frank Belknap Long|Y otros relatos de horror cósmico|LA|XIII|The Hounds of Tindalos (1929)|
886|Zothique|Clark Ashton Smith|El último continente de la Tierra|LA|XIV||
888|La cruz del diablo|Gustavo Adolfo Bécquer|Y otras leyendas sobrenaturales|CS|XI||
890|Los últimos días de la Tierra|Clark Ashton Smith|Relatos de mundos moribundos y futuros remotos|LA|XV||
892|En las montañas de la locura|H. P. Lovecraft||LA|XVI|At the Mountains of Madness (1936)|
895|¿Qué fue eso?|Fitz-James O’Brien|Y otros relatos sobrenaturales|CS|XII|What Was It? (1859)|
897|La sombra y el espejo|Mary Elizabeth Braddon|Una selección de relatos|CS|XIV||
899|Los muertos y los invisibles|Ambrose Bierce|Doce historias de lo inexplicable|CS|XIII||
901|Arsène Lupin, caballero ladrón|Maurice Leblanc||LU|I|Arsène Lupin, gentleman cambrioleur (1907)|
905|Arsène Lupin contra Herlock Sholmès|Maurice Leblanc||LU|II|Arsène Lupin contre Herlock Sholmès (1908)|
1040|Arsène Lupin y la Aguja Hueca|Maurice Leblanc||LU|III|L’Aiguille creuse (1909)|
1042|El libro de los cultos prohibidos|Chambers, Machen, M. R. James, Lovecraft y otros|Dieciséis relatos y quince páginas de documentos|AA|II||
1277|El libro de los objetos malditos|Jacobs, Stevenson, Poe, M. R. James y otros|Catorce relatos y un expediente ilustrado|AA|III||
1283|Drácula|Bram Stoker|Los manuscritos perdidos|AA|IV|Dracula (1897)|
1300|Makt myrkranna|Bram Stoker y Valdimar Ásmundsson|Los poderes de la oscuridad|LA|XIX|Makt myrkranna|El Gabinete Negro
1303|813|Maurice Leblanc|Una aventura de Arsène Lupin|LU|IV|813 (1910)|
1307|El peligro azul|Maurice Renard|Primera traducción al español, hasta donde sabemos|LA|XX|Le Péril bleu (1911)|El Gabinete Negro
1319|El que susurra en la oscuridad|H. P. Lovecraft||LA|XVII|The Whisperer in Darkness (1931)|
1321|El mar de las tinieblas|William Hope Hodgson|Relatos de horror marítimo|LA|XVIII||
1327|La resucitada|Emilia Pardo Bazán|Y otros relatos de lo sobrenatural|CS|XV||
1329|Belfegor, el fantasma del Louvre|Arthur Bernède||CS|XVI|Belphégor ou Le fantôme du Louvre (1927)|
1342|Lo que yace eternamente|H. P. Lovecraft|Los Mitos de Cthulhu en nueve relatos y novelas|LA|ES||El Gabinete Negro
1344|Noche de difuntos|Hoffmann, Irving, Bécquer, Le Fanu, Maupassant y otros|Antología esencial del relato gótico y de fantasmas|CS|ES||El Gabinete Negro
1349|El libro de los licántropos|Petronio, Marie de France, Marryat, Bierce, Saki y otros|Historias de hombres lobo, de Petronio a Saki|AA|V||El Gabinete Negro
1402|El libro de las momias|Poe, Alcott, Conan Doyle, Lovecraft y otros|Relatos de momias y maldiciones del antiguo Egipto|AA|VI||El Gabinete Negro
1431|El huésped de Drácula|Bram Stoker|Y otros relatos sobrenaturales|CS|XVII|Dracula’s Guest (1914)|El Gabinete Negro
1435|La guerra de los mundos|H. G. Wells|Con las ilustraciones originales de Warwick Goble|AA|VII|The War of the Worlds (1898)|El Gabinete Negro
1503|El fantasma de la Ópera|Gaston Leroux|Con las ilustraciones originales de André Castaigne|AA|VIII|Le Fantôme de l’Opéra (1910)|El Gabinete Negro
1505|Bajo la luz roja|Maurice Level|Cuentos crueles|CS|XVIII|Les Portes de l’Enfer (1910)|El Gabinete Negro
'''
C={'CS':'Cámara Sellada','LA':'Límite Abisal','AA':'Archivo Arcano','LU':'Archivo Lupin'}
# Fragmentos: título, párrafos (índices de la extracción o texto), límite de palabras
G={50:('I. El comienzo del horror',[1,2,3]),52:('Capítulo I',[1]),54:('I. El experimento',[1,2,3,4]),69:('Los sauces',[1]),71:('El papel amarillo',[(1,2),3]),74:('Capítulo I',[1,2]),
424:('El templo',[(1,2)]),432:('El Horla',[1,2,3]),441:('La marca de la bestia',[4,5]),443:('El reparador de reputaciones',[]),514:('Berenice',[(1,2),3]),572:('La caída de la Casa Usher, de Edgar Allan Poe',[11]),
635:('La casa y el cerebro',[(1,2),3,4,5]),637:('Capítulo I',[(4,5)]),639:('La llegada del gusano blanco',[(2,3)]),641:('I. En ruta',[2,3]),644:('El hombre de arena. Nataniel a Lotario',[2]),646:('El hallazgo del manuscrito',[1,2]),
874:('Capítulo I',[1,2,3]),876:('I. Historia de la puerta',[2,3,4]),878:('La leyenda de Sleepy Hollow',[7]),880:('El pueblo blanco',[2,3,4,6,7]),882:('Capítulo uno. Un resultado y un prólogo',[1,2]),884:('Los perros de Tíndalos',[1,2,3]),
886:('Xeethra',[3,4]),888:('La cruz del diablo',[1,2]),890:('Fénix',[2,3]),892:('Capítulo I',[1,2]),895:('¿Qué fue eso?',[1,2]),897:('El abrazo frío',[1,2,3,4,5]),899:('Un habitante de Carcosa',[1]),901:('La detención de Arsène Lupin',[1,2,3]),905:('1. El número 514, serie 23',[1,2,3,4,5,6,7,8]),
1040:('1. El disparo',[2,3,4]),1042:('Canción de Cassilda, en «El reparador de reputaciones», de Robert W. Chambers',[]),1277:('La pata de mono, de W. W. Jacobs',[3,4,5,6,7,8]),1283:('Capítulo 1. Del diario de Jonathan Harker',[2]),1300:('I. Diario de Thomas Harker. Bistrita, 3 de mayo',[2]),1303:('I. Una matanza',[1,2,3,4,5,6,7,8]),
1307:('Del capítulo II, «El campo embrujado»',[5]),1319:('Capítulo I',[1]),1321:('Una voz en la noche',[1,2,3,4]),1327:('La cita',[1,2]),1329:('I. La sala de los dioses bárbaros',[1,2,3,4,5,6]),1342:('La llamada de Cthulhu',[(9,)]),1344:('El hombre de arena, de E. T. A. Hoffmann',[2]),
1349:('El soldado lobo, de Petronio',[6,7,8,9]),1402:('La momia, de Jane Webb Loudon',[15]),1431:('El huésped de Drácula',[1,2,3,4,5,6,7,8,9]),1435:('I. La víspera de la guerra',[1]),1503:('I. ¿Es el fantasma?',[1,2,3]),1505:('Bajo la luz roja',[1,2])}
CAP={424:'Y',514:'L',635:'U',637:'C',639:'E',71:'N'}
R={441:[('según varías','según varias'),('un algo de dinero','algo de dinero')],646:[('desploblada','despoblada')],880:[('sin damos','sin darnos')],895:[('manera mas','manera más'),('no es mas','no es más')],52:[('una horas','unas horas')],71:[('iba ser','iba a ser')],74:[('1927—28','1927-28')],897:[('Pero que bello','Pero qué bello')],874:[('Canterville- nos','Canterville— nos')],
876:[('-Respeto','—Respeto'),('Caín -decía','Caín —decía'),('agudeza-.','agudeza—.')],1283:[('Münich','Múnich')],1300:[('las 8. de','las ocho de')],1307:[('«En el Ain','En el Ain')],637:[('del región centro','de la región central')],635:[('obligar a permanecer','obligarnos a permanecer')],644:[],1431:[('*maître* *d’hôtel*','*maître d’hôtel*')]}
HER={886:'Zothique es el último continente de la Tierra: un territorio remoto y crepuscular donde la nigromancia, la magia y el horror forman parte de la vida cotidiana. En estas dieciséis narraciones, reyes, aventureros, amantes y hechiceros se enfrentan a fuerzas que desafían las fronteras entre la vida y la muerte.',
639:'Antes del Necronomicón existió otro libro, del que apenas sobreviven fragmentos. Clark Ashton Smith lo inventó y otros autores lo hicieron suyo. Esta edición reúne los relatos en los que aparece o se menciona el Libro de Eibon, con un estudio introductorio y un apéndice que reconstruye la historia del mito.',
637:'¿Qué se oculta entre las colinas olvidadas de Dunwich? Cuando la extraña familia Whateley comienza a despertar sospechas entre sus vecinos, una cadena de acontecimientos inexplicables revela la existencia de fuerzas que desafían toda comprensión humana.',
572:'Dieciocho casas en las que no conviene pasar la noche. De Poe y Le Fanu a M. R. James y Lovecraft, el primer volumen de Archivo Arcano reúne los grandes relatos de mansiones encantadas en una edición ilustrada, con documentos facsímiles intercalados y ex libris propio.',
424:'Bajo la superficie del océano no hay silencio. Hay memoria. «Mareas negras» reúne cinco relatos de H. P. Lovecraft: Dagón, El templo, La ciudad sin nombre, La llamada de Cthulhu y La casa maldita.',
71:'Una mujer encerrada en una habitación, un papel pintado que no se deja mirar y una mente que empieza a ver movimiento detrás del dibujo. Este volumen reúne cinco relatos de Charlotte Perkins Gilman donde lo doméstico se convierte en prisión y la identidad se fractura.',
74:'Hay lugares que no deberían existir en los mapas. Innsmouth es uno de ellos: un pueblo costero que oculta su sangre, en una de las obras fundamentales del horror cósmico de H. P. Lovecraft.',
901:'Un ladrón elegante, ingenioso y extraordinariamente difícil de atrapar. Los nueve relatos de la colección original de 1907: a bordo de un transatlántico, en una prisión, frente a una caja fuerte o tras el rastro de una joya desaparecida, Lupin demuestra que su mejor arma es la inteligencia.',
1040:'Un asalto sacude el castillo de Ambrumésy y las pistas no conducen a ninguna parte. Isidore Beautrelet, un estudiante que desconfía de las respuestas sencillas, sigue el rastro de Arsène Lupin hasta los acantilados de Étretat y uno de los mayores enigmas de la historia de Francia.',
1283:'En 1897, Bram Stoker publicó Drácula, pero la novela que llegó a las librerías no conserva todas las huellas de su escritura. Esta edición ofrece el texto íntegro y, a su lado, El huésped de Drácula, el desenlace suprimido y las notas preparatorias.',
641:'Francia, 1815. El joven inglés Richard Beckett viaja a París en busca de enseñanzas y se cruza con una misteriosa condesa. Lo que comienza como una historia de amor y azar se convierte en una red de engaños, identidades ocultas y experimentos.',
514:'Desde la belleza enfermiza de Ligeia hasta la obsesión de Berenice, una selección de los relatos más perturbadores de Edgar Allan Poe, donde la razón se fractura y lo sobrenatural se insinúa entre sombras.',
888:'Una cruz de hierro junto a un camino del Segre, un monte donde los difuntos despiertan, una fuente que mira, un órgano que suena solo y un rayo de luna. Cinco leyendas de Gustavo Adolfo Bécquer con diez ilustraciones en blanco y negro.'}
# Láminas: pie por página y texto de la sección
LAM={1402:({38:'«Conversación con una momia», aguafuerte de Abot, según Wögel, 1884',146:'«Lote n.º 249», W. T. Smedley para Harper’s, 1892'},'Las láminas mezclan grabados de época, como los que acompañaron a Poe y a Conan Doyle en el siglo XIX, con ilustraciones hechas para esta edición.'),
1349:({12:'«El hombre lobo», xilografía de Lucas Cranach el Viejo, h. 1512',64:'«La loba blanca», ilustración para esta edición'},'De la xilografía de Cranach, de hacia 1512, a las ilustraciones hechas para esta edición, las láminas acompañan los relatos y los procesos.'),
1435:({40:'«Un policía a caballo atravesó al galope la confusión», Warwick Goble, 1897',154:'«El verdadero marciano», Warwick Goble, 1897'},'Warwick Goble dibujó a los marcianos para la primera publicación de la novela, en Pearson’s Magazine, en 1897. Esta edición recupera dieciséis de aquellas ilustraciones.'),
572:({10:'Ilustración para «La caída de la Casa Usher»',256:'Una de las ilustraciones del volumen'},'Dieciocho ilustraciones en blanco y negro, documentos facsímiles entre los relatos y un ex libris para poner nombre al ejemplar.'),
1042:({11:'Apertura de la primera parte, «Los libros malditos»',115:'Apertura de la segunda parte, «Sociedades secretas»'},'Cinco aperturas ilustradas y quince páginas de documentos reservados: inventarios, fichas de libros ficticios, mapas esquemáticos y testimonios.'),
1277:({293:'Expediente AA-002, «La botella del diablo»',305:'Expediente AA-014, «El huevo de cristal»'},'Cada relato tiene su expediente: catorce fichas ilustradas con la descripción del objeto, su procedencia y la naturaleza del fenómeno. Conviene leerlas después.'),
1283:({51:'«El conde en el umbral»',93:'«Harker en los muros»'},'Dieciséis láminas en blanco y negro acompañan la novela, los textos descartados y los documentos preparatorios.'),
901:({35:'Carta de Arsène Lupin desde la prisión de la Santé',249:'Mapa de los escenarios de Lupin'},'Entre los relatos aparecen los papeles del caso: cartas, documentos y un mapa de los escenarios de Lupin.'),
905:({26:'El billete de lotería, número 514, serie 23',82:'Retrato de Herlock Sholmès'},'Los papeles del duelo se intercalan en la novela: el billete de lotería que lo empieza todo y los retratos de los contendientes.'),
1040:({45:'Retrato de Isidore Beautrelet',15:'Comienzo de la novela'},'Retratos, documentos y otros materiales gráficos se intercalan en la novela, como piezas de un expediente.'),
50:({30:'Carmilla y Laura ven pasar el entierro, Michael Fitzgerald, 1872',48:'Una figura al pie de la cama, D. H. Friston, 1872'},'Carmilla se publicó por entregas en la revista The Dark Blue, con dibujos de Michael Fitzgerald y D. H. Friston. Esta edición recupera ilustraciones de 1872.'),
888:({32:'Ilustración para «El monte de las ánimas»',82:'Ilustración para «El rayo de luna»'},'Diez ilustraciones en blanco y negro, inspiradas en las leyendas de Bécquer, acompañan los relatos.'),
886:({19:'Lámina de «Xeethra»',295:'Una de las seis láminas del volumen'},'Seis láminas en blanco y negro recorren las ruinas, las ciudades y las costas del último continente.'),
892:({10:'Ilustración interior',11:'Comienzo de la novela'},'Una ilustración en blanco y negro abre la expedición a la Antártida, con un prólogo y un apéndice que la sitúan en la obra de Lovecraft.'),
54:({8:'«Pan», dibujo de Aubrey Beardsley, 1894',9:'Comienzo de la novela'},'El Pan de Aubrey Beardsley, dibujado para la portada de la primera edición de 1894, abre también esta.'),
639:({376:'Carta de las estrellas muertas',377:'De Magi Hyperboreis'},'El apéndice reúne facsímiles artísticos del supuesto manuscrito, una cronología del mito y notas sobre Hiperbórea.'),
1307:({17:'Una página del primer capítulo',20:'Comienzo del capítulo II'},'La novela se cuenta con cartas, recortes y piezas de expediente. La edición añade un prólogo, un apéndice y el croquis de 1911 de las huellas en la nieve, rotulado en español.'),
52:({25:'Comienzo del capítulo II',167:'Comienzo del apéndice'},0),646:({46:'Comienzo de «La Bestia del Pozo»',187:'Comienzo del apéndice'},0),441:({56:'Comienzo de «El retorno de Imray»',102:'Comienzo del apéndice'},0),71:({8:'Una página de «El papel amarillo»',69:'Comienzo del apéndice'},0)}
GEN='Así se ven el texto y el apéndice en el libro impreso.'
def corta(ps,m=175):
    o=[];n=0
    for x in ps:
        w=x.split()
        if n+len(w)<=m: o.append(x);n+=len(w);continue
        if n<95:
            fr=re.split(r'(?<=[.!?…»])\s+(?=[A-ZÁÉÍÓÚÑ¿¡«—*])',x);a=''
            for f in fr:
                if a and n+len((a+f).split())>m:break
                a=(a+' '+f).strip()
            o.append(a)
        break
    return o
def lim(t,i):
    for a,b in (('ﬁ','fi'),('ﬂ','fl'),('\u00ad',''),('...','…')): t=t.replace(a,b)
    for a,b in R.get(i,[]):
        if a not in t and False: print('no',i,a)
        t=t.replace(a,b)
    return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',t)
img='BASE/'
out={}
for ln in T.strip().split('\n'):
    i,ti,au,su,c,v,ori,tr=ln.split('|');i=int(i);f=F[str(i)];t,sp=G[i]
    ps=[]
    for s in sp:
        if isinstance(s,tuple):
            x=' '.join(f[j] for j in s)
            if i in CAP: x=CAP[i]+' '.join([re.sub(r' '+CAP[i]+r'$','',f[s[0]])]+[f[j] for j in s[1:]])
            ps.append(x)
        else: ps.append(f[s])
    if i==443: t='El Signo Amarillo';ps=[f[1]+' '+f[2],f[3]]
    if i==880: ps[2]=f[4]+' «prácticos».'
    if i==1042: ps=['<br>'.join(re.sub(r'[*]','',f[j]) for j in (2,3,4)),'<br>'.join(f[j].strip('*') for j in (5,6,7)),'<br>'.join(f[j].strip('*') for j in (8,9,10)),'<br>'.join(f[j].strip('*') for j in (11,12,13))]
    ps=[lim(x,i) for x in (ps if i==1042 else corta(ps))]
    tp=re.sub(r'\s+',' ',' '.join(x[1] for x in P[str(i)][:7]));isbn=re.findall(r'979\d{10}',tp)
    vol='Edición especial' if v=='ES' else ('Dossier '+v if c=='LU' else 'volumen '+v)
    d={}
    d['Colección']=C[c]+', '+(vol[0].lower()+vol[1:] if v=='ES' else vol)
    if i not in(69,878): d['Páginas']=str(len(P[str(i)]))
    if ori:d['Título original']=ori
    if tr:d['Traducción']=tr
    inc=['prólogo']+(['apéndice'] if str(i) in json.load(open('ap.json')) or i in(1283,) else [])
    d['Incluye']='Prólogo y apéndice' if len(inc)>1 else 'Prólogo y documentos' if i in(1042,) else 'Prólogo y expediente ilustrado'
    if i==1307:isbn=['9798145197211']
    if isbn:d['ISBN']=isbn[0]
    e=dict(titulo=ti,autor=au,subtitulo=su,volumen=vol[0].upper()+vol[1:] if v=='ES' else vol,sinopsis=HER.get(i,''),fragmento=dict(titulo=t,texto=''.join(f'<p>{x}</p>' for x in ps)),datos=d)
    if i==1503:
        e['sinopsis']='En los sótanos de la Ópera de París vive alguien que reserva siempre el mismo palco, cobra un sueldo y no perdona una negativa. Los tramoyistas lo llaman el fantasma. Christine Daaé, que ha aprendido a cantar con él sin verlo, lo llama el Ángel de la Música.'
        e['libro']=['el-fantasma-de-la-opera_libro-3d.webp',1018,1369]
        e['laminas']=[['el-fantasma-de-la-opera_lamina-muerte-roja.jpg',900,1383,'La Muerte Roja baja la escalinata, André Castaigne, 1911'],['el-fantasma-de-la-opera_lamina-lira-de-apolo.jpg',900,1240,'Christine y Raoul bajo la lira de Apolo, André Castaigne, 1911']]
        e['dentro']='André Castaigne puso imagen a la novela para su edición estadounidense de 1911. Esta edición recupera sus cinco láminas, en blanco y negro y a página completa.'
        e['obra']='<p>Leroux era periodista, y se nota. Publicó la novela por entregas en el diario <em>Le Gaulois</em>, entre septiembre de 1909 y enero de 1910, y la armó como un caso: con testigos, papeles y un narrador convencido de que el fantasma existió.</p><p>Parte de su escenario es real. Bajo el edificio hay de verdad una gran cisterna, que en el libro se convierte en el lago de Erik.</p>'
        e['obra_titulo']='Una investigación, no un cuento'
    else:
        r=I[str(i)];e['libro']=r['libro'];pie,de=LAM.get(i,({},0));e['laminas']=[]
        for n,w,h,m,pg in r['lam']:
            q=pie.get(pg) or ('Comienzo del apéndice' if pg==r['lam'][-1][4] else 'Primera página de '+(('el relato' if i in(637,874,1319) else 'la novela') if t.startswith(('Cap','I. ','1. ','I.')) and '«' not in t else '«'+t.split(', de ')[0].split('. Nat')[0]+'»'))
            e['laminas'].append([n,w,h,q.replace('de el ','del ')])
        e['dentro']=de or GEN
    out[i]=e
json.dump(out,open('/home/user/gabinete-imagenes/web/fichas/catalogo.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for i,e in out.items():
        w=re.sub('<[^>]+>',' ',e['fragmento']['texto']);print(i,e['titulo'],'|',list(e['datos'].items())[1:],'|',[l[3] for l in e['laminas']],'|',e['fragmento']['titulo'],len(w.split()),'|',w.strip()[:60],'…',w.strip()[-90:])
