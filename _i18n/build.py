#!/usr/bin/env python3
"""Genera la web en castellano (/), català (/ca/) e inglés (/en/).

Fuente: _i18n/base.es.html (la versión en castellano).
Uso:    python3 _i18n/build.py   (desde la raíz del repositorio)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://mapomotorsport.com"
LANGS = {"es": "/", "ca": "/ca/", "en": "/en/"}

# Pares (texto en castellano, traducción). Se sustituyen todas las apariciones.
T = {
"ca": [
 ('<html lang="es">', '<html lang="ca">'),
 ("MAPO Motorsport · Equipo de asistencia de rallies | Xevi Pons", "MAPO Motorsport · Equip d'assistència de ral·lis | Xevi Pons"),
 ("MAPO Motorsport: asistencia mecánica, ingeniería y logística para pilotos de rally. Equipo dirigido por Xevi Pons, con circuito propio en La Codina (Barcelona).",
  "MAPO Motorsport: assistència mecànica, enginyeria i logística per a pilots de ral·li. Equip dirigit per Xevi Pons, amb circuit propi a La Codina (Barcelona)."),
 ("Asistencia mecánica, ingeniería y logística para pilotos de rally.", "Assistència mecànica, enginyeria i logística per a pilots de ral·li."),
 ("Equipo de rallies con asistencia mecánica, ingeniería y logística para pilotos. Dirigido por Xevi Pons, con circuito propio en La Codina.",
  "Equip de ral·lis amb assistència mecànica, enginyeria i logística per a pilots. Dirigit per Xevi Pons, amb circuit propi a La Codina."),
 ("MAPO Motorsport, inicio", "MAPO Motorsport, inici"),
 ('aria-label="Abrir menú"', 'aria-label="Obrir el menú"'),
 ('aria-label="Secciones"', 'aria-label="Seccions"'),
 (">Equipo</a>", ">Equip</a>"),
 (">Servicios</a>", ">Serveis</a>"),
 (">Cómo trabajamos</a>", ">Com treballem</a>"),
 (">Academia</a>", ">Acadèmia</a>"),
 (">Galería</a>", ">Galeria</a>"),
 (">Contacto</a>", ">Contacte</a>"),
 (">Contactar</a>", ">Contacta'ns</a>"),
 ('<h1>Tú pilotas. <span class="or">Nosotros</span> nos ocupamos del resto.</h1>',
  '<h1>Tu pilotes. <span class="or">Nosaltres</span> ens ocupem de la resta.</h1>'),
 ("Equipo de rallies con asistencia mecánica, ingeniería y logística bajo un mismo techo. Del primer test a la última especial, tu coche llega a punto y tú llegas tranquilo.",
  "Equip de ral·lis amb assistència mecànica, enginyeria i logística sota un mateix sostre. Del primer test a l'últim tram, el teu cotxe arriba a punt i tu arribes tranquil."),
 ("Prepara tu temporada", "Prepara la teva temporada"),
 ("Ver servicios", "Veure els serveis"),
 ("Toyota GR Yaris asistido por MAPO en una carretera de montaña al atardecer, con el mar al fondo",
  "Toyota GR Yaris assistit per MAPO en una carretera de muntanya al capvespre, amb el mar al fons"),
 ('aria-label="MAPO en cifras"', 'aria-label="MAPO en xifres"'),
 ("año de fundación", "any de fundació"),
 ("campeón del mundo S2000 al frente", "campió del món S2000 al capdavant"),
 ("circuito propio con múltiples trazados", "circuit propi amb múltiples traçats"),
 ("Del nacional al WRC", "Del nacional al WRC"),
 ("asistencia allí donde corras", "assistència allà on corris"),
 ("<h2>El equipo</h2>", "<h2>L'equip</h2>"),
 ("Atención al detalle y calidad en cada rally.", "Atenció al detall i qualitat a cada ral·li."),
 ("MAPO Motorsport nace en 2021 de la mano de <strong>Xevi Pons</strong>: campeón del mundo de S2000, vencedor de numerosos campeonatos nacionales, piloto del Dakar y formador de pilotos en la Xevi Pons Rally Academy.",
  "MAPO Motorsport neix el 2021 de la mà d'en <strong>Xevi Pons</strong>: campió del món de S2000, guanyador de nombrosos campionats estatals, pilot del Dakar i formador de pilots a la Xevi Pons Rally Academy."),
 ("Esa experiencia se traduce en un servicio completo para el piloto: mecánica, ingeniería y logística resueltas por un mismo equipo, con un único interlocutor y respuestas rápidas cuando el reloj aprieta.",
  "Aquesta experiència es tradueix en un servei complet per al pilot: mecànica, enginyeria i logística resoltes per un mateix equip, amb un únic interlocutor i respostes ràpides quan el rellotge apreta."),
 ("Piloto y copiloto celebrando en el podio con un Škoda naranja preparado por MAPO", "Pilot i copilot celebrant-ho al podi amb un Škoda taronja preparat per MAPO"),
 ("Celebración en el podio con un coche asistido por MAPO.", "Celebració al podi amb un cotxe assistit per MAPO."),
 ("<h2>Servicios</h2>", "<h2>Serveis</h2>"),
 ("Todo lo que necesita un programa de rallies, sin que tengas que coordinar a nadie más.", "Tot el que necessita un programa de ral·lis, sense que hagis de coordinar ningú més."),
 ("<h3>Asistencia mecánica</h3>", "<h3>Assistència mecànica</h3>"),
 ("Mecánicos con mucha experiencia en competición que mantienen el coche en su mejor estado, buscan la máxima fiabilidad y reaccionan rápido ante cualquier imprevisto.",
  "Mecànics amb molta experiència en competició que mantenen el cotxe en el millor estat, busquen la màxima fiabilitat i reaccionen ràpid davant de qualsevol imprevist."),
 ("<h3>Ingeniería y puesta a punto</h3>", "<h3>Enginyeria i posada a punt</h3>"),
 ("Escuchamos tus sensaciones tras cada tramo y ajustamos el coche para que responda como tú quieres. Te aconsejamos para exprimir cada evento.",
  "Escoltem les teves sensacions després de cada tram i ajustem el cotxe perquè respongui com tu vols. T'aconsellem per treure el màxim de cada prova."),
 ("<h3>Logística</h3>", "<h3>Logística</h3>"),
 ("Nos encargamos de que el coche, el material y el equipo técnico lleguen a cada rally a tiempo, para que tú solo pienses en conducir.",
  "Ens encarreguem que el cotxe, el material i l'equip tècnic arribin a cada ral·li a temps, perquè tu només pensis a conduir."),
 ("<h3>Imagen y patrocinio</h3>", "<h3>Imatge i patrocini</h3>"),
 ("Los resultados fuera del tramo también cuentan. Te ayudamos con tu imagen, tu dossier de piloto y la búsqueda de patrocinadores.",
  "Els resultats fora del tram també compten. T'ajudem amb la teva imatge, el teu dossier de pilot i la cerca de patrocinadors."),
 ("<h3>Experiencia completa</h3>", "<h3>Experiència completa</h3>"),
 ("Un buen rally es un coche rápido y también un buen ambiente en la asistencia. Incluimos <strong>catering</strong> durante el evento y <strong>seguimiento en redes sociales</strong> de la prueba. En las citas del <strong>WRC</strong>, además, te acompañamos con un servicio de <strong>reconocimientos</strong>.",
  "Un bon ral·li és un cotxe ràpid i també un bon ambient a l'assistència. Incloem <strong>càtering</strong> durant la prova i <strong>seguiment a les xarxes socials</strong>. A les cites del <strong>WRC</strong>, a més, t'acompanyem amb un servei de <strong>reconeixements</strong>."),
 ("Carpa de asistencia de MAPO de noche con un coche en revisión", "Carpa d'assistència de MAPO de nit amb un cotxe en revisió"),
 ("Carpa de MAPO en el parque de asistencia con un Škoda Rally2", "Carpa de MAPO al parc d'assistència amb un Škoda Rally2"),
 ("<h2>Cómo trabajamos</h2>", "<h2>Com treballem</h2>"),
 ("Orden y claridad: sabes en todo momento en qué estado está tu coche y qué se ha hecho en él.", "Ordre i claredat: saps en tot moment en quin estat és el teu cotxe i què s'hi ha fet."),
 ("<h3>Revisión a fondo, siempre</h3>", "<h3>Revisió a fons, sempre</h3>"),
 ("Durante cada prueba y al terminarla, el coche se revisa entero, sin dejar nada para luego.", "Durant cada prova i en acabar-la, el cotxe es revisa sencer, sense deixar res per a després."),
 ("<h3>Todo queda registrado</h3>", "<h3>Tot queda registrat</h3>"),
 ("Controlamos cada pieza y su desgaste y lo dejamos anotado, para anticiparnos a los problemas antes de que aparezcan.",
  "Controlem cada peça i el seu desgast i ho deixem anotat, per anticipar-nos als problemes abans que apareguin."),
 ("<h3>Kilómetros antes del crono</h3>", "<h3>Quilòmetres abans del crono</h3>"),
 ("Organizamos jornadas de test y coaching antes del rally, porque cada kilómetro previo vale oro cuando empieza a correr el cronómetro.",
  "Organitzem jornades de test i coaching abans del ral·li, perquè cada quilòmetre previ val or quan el cronòmetre comença a córrer."),
 ("<h3>Imagen cuidada</h3>", "<h3>Imatge cuidada</h3>"),
 ("Como opción, te asesoramos en imagen, portfolio y patrocinio para que tu proyecto crezca también fuera de los tramos.",
  "Opcionalment, t'assessorem en imatge, portfolio i patrocini perquè el teu projecte creixi també fora dels trams."),
 ("Taller de MAPO con un Škoda Rally2 blanco y piezas de recambio", "Taller de MAPO amb un Škoda Rally2 blanc i peces de recanvi"),
 ("Vista aérea de un coche rodando en el trazado de tierra del Circuit La Codina", "Vista aèria d'un cotxe rodant pel traçat de terra del Circuit La Codina"),
 ("Coaching de pilotos de la mano de Xevi Pons, para mejorar tu técnica y llegar a cada rally con el trabajo hecho.",
  "Coaching de pilots de la mà d'en Xevi Pons, per millorar la teva tècnica i arribar a cada ral·li amb la feina feta."),
 ("Nuestro circuito propio, pensado para rodar con la máxima seguridad. Ofrece muchas variantes y trazados, todos muy técnicos, para adaptar cada jornada a lo que necesites. Abierto desde 2012, cuenta con todos los permisos y homologaciones ambientales, y su explanada de pruebas y el paddock lo convierten en el lugar ideal para cualquier tipo de test.",
  "El nostre circuit propi, pensat per rodar amb la màxima seguretat. Ofereix moltes variants i traçats, tots molt tècnics, per adaptar cada jornada al que necessitis. Obert des del 2012, té tots els permisos i homologacions ambientals, i l'esplanada de proves i el paddock el converteixen en el lloc ideal per a qualsevol tipus de test."),
 ("<b>Variantes</b><span>múltiples trazados técnicos</span>", "<b>Variants</b><span>múltiples traçats tècnics</span>"),
 ("<span>año de apertura</span>", "<span>any d'obertura</span>"),
 ("<span>y explanada de pruebas</span>", "<span>i esplanada de proves</span>"),
 ("<h2>En los tramos</h2>", "<h2>Als trams</h2>"),
 ('aria-label="Foto anterior"', 'aria-label="Foto anterior"'),
 ('aria-label="Foto siguiente"', 'aria-label="Foto següent"'),
 ('aria-label="Galería de fotos"', 'aria-label="Galeria de fotos"'),
 ("Škoda naranja en asfalto con las ruedas en el aire", "Škoda taronja sobre asfalt amb les rodes a l'aire"),
 ("<figcaption>Asfalto.</figcaption>", "<figcaption>Asfalt.</figcaption>"),
 ("Škoda Rally2 derrapando sobre tierra entre una nube de polvo al atardecer", "Škoda Rally2 derrapant sobre terra entre un núvol de pols al capvespre"),
 ("<figcaption>Tierra.</figcaption>", "<figcaption>Terra.</figcaption>"),
 ("Škoda Rally2 azul y blanco en pleno salto", "Škoda Rally2 blau i blanc en ple salt"),
 ("<figcaption>En el aire.</figcaption>", "<figcaption>A l'aire.</figcaption>"),
 ("Equipo celebrando en el podio del Rally Sweden del WRC", "Equip celebrant-ho al podi del Rally Sweden del WRC"),
 ("Mecánico de MAPO revisando los frenos de un Toyota GR Yaris en la carpa de asistencia", "Mecànic de MAPO revisant els frens d'un Toyota GR Yaris a la carpa d'assistència"),
 ("<figcaption>En la asistencia.</figcaption>", "<figcaption>A l'assistència.</figcaption>"),
 ("¿Hablamos de tu próximo rally?", "Parlem del teu proper ral·li?"),
 ("Cuéntanos qué coche llevas, qué campeonato quieres correr y qué necesitas. Te respondemos con una propuesta a tu medida.",
  "Explica'ns quin cotxe portes, quin campionat vols córrer i què necessites. Et responem amb una proposta a mida."),
 ("<small>Correo</small>", "<small>Correu</small>"),
 ("<small>Dónde estamos</small>", "<small>On som</small>"),
 ("<span>Ver mapa</span><small>Se cargará Google Maps</small>", "<span>Veure el mapa</span><small>Es carregarà Google Maps</small>"),
 ("Abrir en Google Maps ↗", "Obrir a Google Maps ↗"),
 ("Esta web no utiliza cookies propias. El mapa de Google solo se carga si lo pides.", "Aquesta web no utilitza galetes pròpies. El mapa de Google només es carrega si ho demanes."),
 ("Ubicación del Circuit de la Codina en Google Maps", "Ubicació del Circuit de la Codina a Google Maps"),
],
"en": [
 ('<html lang="es">', '<html lang="en">'),
 ("MAPO Motorsport · Equipo de asistencia de rallies | Xevi Pons", "MAPO Motorsport · Rally service team | Xevi Pons"),
 ("MAPO Motorsport: asistencia mecánica, ingeniería y logística para pilotos de rally. Equipo dirigido por Xevi Pons, con circuito propio en La Codina (Barcelona).",
  "MAPO Motorsport: mechanical service, engineering and logistics for rally drivers. A team led by Xevi Pons, with its own circuit at La Codina (Barcelona)."),
 ("Asistencia mecánica, ingeniería y logística para pilotos de rally.", "Mechanical service, engineering and logistics for rally drivers."),
 ("Equipo de rallies con asistencia mecánica, ingeniería y logística para pilotos. Dirigido por Xevi Pons, con circuito propio en La Codina.",
  "Rally team providing mechanical service, engineering and logistics for drivers. Led by Xevi Pons, with its own circuit at La Codina."),
 ("MAPO Motorsport, inicio", "MAPO Motorsport, home"),
 ('aria-label="Abrir menú"', 'aria-label="Open menu"'),
 ('aria-label="Secciones"', 'aria-label="Sections"'),
 (">Equipo</a>", ">Team</a>"),
 (">Servicios</a>", ">Services</a>"),
 (">Cómo trabajamos</a>", ">How we work</a>"),
 (">Academia</a>", ">Academy</a>"),
 (">Galería</a>", ">Gallery</a>"),
 (">Contacto</a>", ">Contact</a>"),
 (">Contactar</a>", ">Get in touch</a>"),
 ('<h1>Tú pilotas. <span class="or">Nosotros</span> nos ocupamos del resto.</h1>',
  '<h1>You drive. <span class="or">We</span> take care of the rest.</h1>'),
 ("Equipo de rallies con asistencia mecánica, ingeniería y logística bajo un mismo techo. Del primer test a la última especial, tu coche llega a punto y tú llegas tranquilo.",
  "A rally team with mechanical service, engineering and logistics under one roof. From the first test to the final stage, your car arrives ready and you arrive relaxed."),
 ("Prepara tu temporada", "Plan your season"),
 ("Ver servicios", "See our services"),
 ("Toyota GR Yaris asistido por MAPO en una carretera de montaña al atardecer, con el mar al fondo",
  "Toyota GR Yaris serviced by MAPO on a mountain road at sunset, with the sea in the background"),
 ('aria-label="MAPO en cifras"', 'aria-label="MAPO at a glance"'),
 ("año de fundación", "year founded"),
 ("campeón del mundo S2000 al frente", "S2000 world champion at the helm"),
 ("circuito propio con múltiples trazados", "our own circuit with multiple layouts"),
 ("Del nacional al WRC", "From national events to WRC"),
 ("asistencia allí donde corras", "service wherever you race"),
 ("<h2>El equipo</h2>", "<h2>The team</h2>"),
 ("Atención al detalle y calidad en cada rally.", "Attention to detail and quality at every rally."),
 ("MAPO Motorsport nace en 2021 de la mano de <strong>Xevi Pons</strong>: campeón del mundo de S2000, vencedor de numerosos campeonatos nacionales, piloto del Dakar y formador de pilotos en la Xevi Pons Rally Academy.",
  "MAPO Motorsport was founded in 2021 by <strong>Xevi Pons</strong>: S2000 world champion, winner of numerous national championships, Dakar driver and driver coach at the Xevi Pons Rally Academy."),
 ("Esa experiencia se traduce en un servicio completo para el piloto: mecánica, ingeniería y logística resueltas por un mismo equipo, con un único interlocutor y respuestas rápidas cuando el reloj aprieta.",
  "That experience becomes a complete service for the driver: mechanics, engineering and logistics handled by one team, with a single point of contact and quick answers when the clock is ticking."),
 ("Piloto y copiloto celebrando en el podio con un Škoda naranja preparado por MAPO", "Driver and co-driver celebrating on the podium with an orange Škoda prepared by MAPO"),
 ("Celebración en el podio con un coche asistido por MAPO.", "Podium celebration with a car serviced by MAPO."),
 ("<h2>Servicios</h2>", "<h2>Services</h2>"),
 ("Todo lo que necesita un programa de rallies, sin que tengas que coordinar a nadie más.", "Everything a rally programme needs, without you having to coordinate anyone else."),
 ("<h3>Asistencia mecánica</h3>", "<h3>Mechanical service</h3>"),
 ("Mecánicos con mucha experiencia en competición que mantienen el coche en su mejor estado, buscan la máxima fiabilidad y reaccionan rápido ante cualquier imprevisto.",
  "Mechanics with extensive competition experience who keep the car in top condition, aim for maximum reliability and react fast to anything unexpected."),
 ("<h3>Ingeniería y puesta a punto</h3>", "<h3>Engineering and set-up</h3>"),
 ("Escuchamos tus sensaciones tras cada tramo y ajustamos el coche para que responda como tú quieres. Te aconsejamos para exprimir cada evento.",
  "We listen to your feedback after every stage and adjust the car so it responds the way you want. We advise you to get the most out of every event."),
 ("<h3>Logística</h3>", "<h3>Logistics</h3>"),
 ("Nos encargamos de que el coche, el material y el equipo técnico lleguen a cada rally a tiempo, para que tú solo pienses en conducir.",
  "We make sure the car, the equipment and the technical crew reach every rally on time, so all you have to think about is driving."),
 ("<h3>Imagen y patrocinio</h3>", "<h3>Image and sponsorship</h3>"),
 ("Los resultados fuera del tramo también cuentan. Te ayudamos con tu imagen, tu dossier de piloto y la búsqueda de patrocinadores.",
  "Results off the stage count too. We help you with your image, your driver portfolio and finding sponsors."),
 ("<h3>Experiencia completa</h3>", "<h3>The full experience</h3>"),
 ("Un buen rally es un coche rápido y también un buen ambiente en la asistencia. Incluimos <strong>catering</strong> durante el evento y <strong>seguimiento en redes sociales</strong> de la prueba. En las citas del <strong>WRC</strong>, además, te acompañamos con un servicio de <strong>reconocimientos</strong>.",
  "A good rally means a fast car and a good atmosphere in the service park. We include <strong>catering</strong> during the event and <strong>social media coverage</strong>. At <strong>WRC</strong> rounds we also support you with a <strong>recce</strong> service."),
 ("Carpa de asistencia de MAPO de noche con un coche en revisión", "MAPO service tent at night with a car being checked"),
 ("Carpa de MAPO en el parque de asistencia con un Škoda Rally2", "MAPO tent in the service park with a Škoda Rally2"),
 ("<h2>Cómo trabajamos</h2>", "<h2>How we work</h2>"),
 ("Orden y claridad: sabes en todo momento en qué estado está tu coche y qué se ha hecho en él.", "Order and clarity: you always know what condition your car is in and what has been done to it."),
 ("<h3>Revisión a fondo, siempre</h3>", "<h3>A thorough check, every time</h3>"),
 ("Durante cada prueba y al terminarla, el coche se revisa entero, sin dejar nada para luego.", "During every event and after it, the whole car is checked, with nothing left for later."),
 ("<h3>Todo queda registrado</h3>", "<h3>Everything is logged</h3>"),
 ("Controlamos cada pieza y su desgaste y lo dejamos anotado, para anticiparnos a los problemas antes de que aparezcan.",
  "We track every part and its wear and keep it on record, so we can get ahead of problems before they appear."),
 ("<h3>Kilómetros antes del crono</h3>", "<h3>Miles before the clock starts</h3>"),
 ("Organizamos jornadas de test y coaching antes del rally, porque cada kilómetro previo vale oro cuando empieza a correr el cronómetro.",
  "We organise test and coaching days before the rally, because every mile you do beforehand is worth its weight in gold once the clock starts."),
 ("<h3>Imagen cuidada</h3>", "<h3>A polished image</h3>"),
 ("Como opción, te asesoramos en imagen, portfolio y patrocinio para que tu proyecto crezca también fuera de los tramos.",
  "As an option, we advise you on image, portfolio and sponsorship so your project also grows away from the stages."),
 ("Taller de MAPO con un Škoda Rally2 blanco y piezas de recambio", "MAPO workshop with a white Škoda Rally2 and spare parts"),
 ("Vista aérea de un coche rodando en el trazado de tierra del Circuit La Codina", "Aerial view of a car driving on the gravel layout at Circuit La Codina"),
 ("Coaching de pilotos de la mano de Xevi Pons, para mejorar tu técnica y llegar a cada rally con el trabajo hecho.",
  "Driver coaching with Xevi Pons, to sharpen your technique and arrive at every rally with the homework done."),
 ("Nuestro circuito propio, pensado para rodar con la máxima seguridad. Ofrece muchas variantes y trazados, todos muy técnicos, para adaptar cada jornada a lo que necesites. Abierto desde 2012, cuenta con todos los permisos y homologaciones ambientales, y su explanada de pruebas y el paddock lo convierten en el lugar ideal para cualquier tipo de test.",
  "Our own circuit, designed for driving with maximum safety. It offers many variants and layouts, all highly technical, so every session can be tailored to what you need. Open since 2012, it holds all the required permits and environmental approvals, and its test area and paddock make it the ideal place for any kind of testing."),
 ("<b>Variantes</b><span>múltiples trazados técnicos</span>", "<b>Variants</b><span>multiple technical layouts</span>"),
 ("<span>año de apertura</span>", "<span>year opened</span>"),
 ("<span>y explanada de pruebas</span>", "<span>and test area</span>"),
 ("<h2>En los tramos</h2>", "<h2>On the stages</h2>"),
 ('aria-label="Foto anterior"', 'aria-label="Previous photo"'),
 ('aria-label="Foto siguiente"', 'aria-label="Next photo"'),
 ('aria-label="Galería de fotos"', 'aria-label="Photo gallery"'),
 ("Škoda naranja en asfalto con las ruedas en el aire", "Orange Škoda on tarmac with its wheels in the air"),
 ("<figcaption>Asfalto.</figcaption>", "<figcaption>Tarmac.</figcaption>"),
 ("Škoda Rally2 derrapando sobre tierra entre una nube de polvo al atardecer", "Škoda Rally2 sliding on gravel through a cloud of dust at sunset"),
 ("<figcaption>Tierra.</figcaption>", "<figcaption>Gravel.</figcaption>"),
 ("Škoda Rally2 azul y blanco en pleno salto", "Blue and white Škoda Rally2 mid-jump"),
 ("<figcaption>En el aire.</figcaption>", "<figcaption>Airborne.</figcaption>"),
 ("Equipo celebrando en el podio del Rally Sweden del WRC", "Team celebrating on the podium at WRC Rally Sweden"),
 ("Mecánico de MAPO revisando los frenos de un Toyota GR Yaris en la carpa de asistencia", "MAPO mechanic checking the brakes of a Toyota GR Yaris in the service tent"),
 ("<figcaption>En la asistencia.</figcaption>", "<figcaption>In the service park.</figcaption>"),
 ("¿Hablamos de tu próximo rally?", "Shall we talk about your next rally?"),
 ("Cuéntanos qué coche llevas, qué campeonato quieres correr y qué necesitas. Te respondemos con una propuesta a tu medida.",
  "Tell us what car you drive, which championship you want to enter and what you need. We'll reply with a proposal tailored to you."),
 ("<small>Correo</small>", "<small>Email</small>"),
 ("<small>Dónde estamos</small>", "<small>Where we are</small>"),
 ("<span>Ver mapa</span><small>Se cargará Google Maps</small>", "<span>Show map</span><small>Google Maps will be loaded</small>"),
 ("Abrir en Google Maps ↗", "Open in Google Maps ↗"),
 ("Esta web no utiliza cookies propias. El mapa de Google solo se carga si lo pides.", "This website does not use its own cookies. The Google map only loads if you ask for it."),
 ("Ubicación del Circuit de la Codina en Google Maps", "Location of Circuit de la Codina on Google Maps"),
],
}

LANG_CSS = """
.lang{display:flex;gap:2px;margin-left:8px;border:1px solid var(--line);border-radius:6px;padding:3px}
.lang a{font-size:13px;font-weight:600;text-decoration:none;color:var(--soft);padding:6px 9px;border-radius:4px;min-width:34px;text-align:center;line-height:1.2}
.lang a:hover{color:#fff;background:#1a1b1d}
.lang a[aria-current]{background:var(--or);color:#000}
@media(max-width:900px){.lang{margin-left:auto;order:3}.nav .menu{order:4;margin-left:8px}}
@media(max-width:380px){.lang a{padding:6px 6px;min-width:28px}}
"""

def lang_switch(cur):
    label = {"es": "Idioma", "ca": "Idioma", "en": "Language"}[cur]
    names = {"es": "Castellano", "ca": "Català", "en": "English"}
    items = []
    for code, path in LANGS.items():
        cur_attr = ' aria-current="true"' if code == cur else ""
        items.append(f'<a href="{path}" hreflang="{code}" lang="{code}" title="{names[code]}"{cur_attr}>{code.upper()}</a>')
    return f'<div class="lang" role="navigation" aria-label="{label}">' + "".join(items) + "</div>"

def common(html, code):
    # rutas absolutas para que funcionen desde /ca/ y /en/
    html = html.replace('src="img/', 'src="/img/').replace('href="fonts/', 'href="/fonts/').replace("url(fonts/", "url(/fonts/")
    url = SITE + LANGS[code]
    html = html.replace('<link rel="canonical" href="https://mapomotorsport.com/">', f'<link rel="canonical" href="{url}">')
    html = html.replace('<meta property="og:url" content="https://mapomotorsport.com/">', f'<meta property="og:url" content="{url}">')
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">\n' for c, p in LANGS.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/">\n'
    og = {"es": "es_ES", "ca": "ca_ES", "en": "en_GB"}[code]
    html = html.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">\n{alts}<meta property="og:locale" content="{og}">', 1)
    html = html.replace('"url":"https://mapomotorsport.com/"', f'"url":"{url}"', 1)
    # selector de idioma en la cabecera
    anchor = '\n  <a class="btn" href="#contacto">'
    assert html.count(anchor) == 1, html.count(anchor)
    html = html.replace(anchor, "\n  " + lang_switch(code) + anchor, 1)
    html = html.replace("@media(max-width:900px){", LANG_CSS + "@media(max-width:900px){", 1)
    return html

def build():
    base = open(os.path.join(ROOT, "_i18n", "base.es.html"), encoding="utf-8").read()
    outs = {"es": common(base, "es")}
    for code, pairs in T.items():
        h = base
        for es, tr in pairs:
            if es not in h:
                sys.exit(f"[{code}] no encuentro: {es[:70]}")
            h = h.replace(es, tr)
        outs[code] = common(h, code)
    for code, html in outs.items():
        d = os.path.join(ROOT, LANGS[code].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
        # comprobar que el JSON-LD sigue siendo válido
        json.loads(re.search(r'ld\+json">(.*?)</script>', html, re.S).group(1))
    # sitemap con alternativas por idioma
    alt = "".join(f'    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{p}"/>\n' for c, p in LANGS.items())
    urls = "".join(f"  <url>\n    <loc>{SITE}{p}</loc>\n{alt}  </url>\n" for p in LANGS.values())
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")
    print("ok:", ", ".join(LANGS.values()))

if __name__ == "__main__":
    build()
