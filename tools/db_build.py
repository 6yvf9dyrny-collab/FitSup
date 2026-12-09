# Costruisce public/esercizi.json: database di esercizi, mobilità e routine di mobilità.
# Uso: python3 tools/db_build.py   (dalla cartella del progetto)
# Gli esercizi "storici" (quelli che c'erano in index.html) mantengono nome e dati: le schede
# già salvate e i modelli li cercano per nome.
import json, re, sys, collections, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MUSCOLI = ['Petto','Petto alto','Petto basso','Schiena','Trapezio','Deltoidi anteriori','Deltoidi laterali',
 'Deltoidi posteriori','Cuffia dei rotatori','Bicipiti','Bicipiti (capo lungo)','Bicipiti (capo breve)','Brachiale','Tricipiti',
 'Tricipiti (capo lungo)','Avambracci','Dentato','Addome','Lombari','Quadricipiti','Femorali','Glutei',
 'Adduttori','Polpacci','Tibiali','Altro']
AREE = ['Spalle e scapole','Colonna toracica','Anche','Caviglie','Polsi e gomiti','Core e bacino','Collo']

# recupero consigliato per categoria: H pesante multiarticolare, M multiarticolare, I isolamento, S piccoli muscoli/core
REC = {'H': 180, 'M': 120, 'I': 90, 'S': 60}

# ---------------------------------------------------------------- esercizi storici
# (nome, muscolo, attrezzo, serie, descrizione, categoria recupero, unilaterale)
STORICI = [
('Chest manubri','Petto','Manubri','4x8','Spinta su panca piana, scapole addotte e gomiti a 45°.','M',0),
('Panca piana bilanciere','Petto','Bilanciere','4x6','Esercizio base di forza per il petto.','H',0),
('Chest press macchina','Petto','Macchina','3x10','Comoda per spingere vicino al cedimento in sicurezza.','M',0),
('Chest manubri 45°','Petto alto','Manubri','3x8-10','Panca inclinata a circa 30° per la parte alta.','M',0),
('Croci cavo alto','Petto basso','Cavi','3x12','Dall’alto verso il basso: parte bassa del petto.','I',0),
('Croci cavi bassi','Petto alto','Cavi','3x12','Dal basso verso l’alto: parte alta del petto.','I',0),
('Croci pec deck','Petto','Macchina','3x12','Isolamento con tensione costante.','I',0),
('Dip alle parallele','Petto basso','Corpo libero','3x8','Busto inclinato in avanti per coinvolgere il petto.','M',0),
('Push-up','Petto','Corpo libero','3xMAX','Corpo in linea, petto fino a terra.','I',0),
('Lat machine','Schiena','Cavi','4x8','Porta i gomiti verso le tasche, non tirare con le braccia.','M',0),
('Pulldown cavo singolo','Schiena','Cavi','3x10','Un braccio alla volta, più allungamento del dorsale.','M',1),
('Trazioni alla sbarra','Schiena','Sbarra','3xMAX','Presa prona, scapole verso il basso prima di tirare.','M',0),
('Rematore con bilanciere','Schiena','Bilanciere','3x8','Busto a 45°, schiena neutra.','M',0),
('Rematore manubrio a un braccio','Schiena','Manubri','3x10','Appoggio su panca, tira il gomito verso l’anca.','M',1),
('Low row 45°','Schiena','Cavi','3x10','Spessore della schiena, gomiti vicini al busto.','M',0),
('Pulley basso','Schiena','Cavi','3x10','Presa neutra, pausa di un secondo in contrazione.','M',0),
('T-bar row','Schiena','Bilanciere','3x8','Carico alto, busto stabile.','M',0),
('Pullover ai cavi','Schiena','Cavi','3x12','Braccia quasi tese, porta le mani dall’alto fino alle cosce.','I',0),
('Shrugs con manubri','Trapezio','Manubri','3x12','Spalle verso le orecchie, senza ruotarle.','S',0),
('Lento avanti manubri','Deltoidi anteriori','Manubri','3x8','Seduto con schienale, gomiti leggermente avanti.','M',0),
('Military press','Deltoidi anteriori','Bilanciere','4x6','In piedi, addome contratto.','H',0),
('Alzate frontali','Deltoidi anteriori','Manubri','3x12','Fino all’altezza degli occhi.','I',0),
('Lateral raises','Deltoidi laterali','Manubri','3x12','Gomiti leggermente piegati, senza slancio.','I',0),
('Alzate laterali ai cavi','Deltoidi laterali','Cavi','3x12','Tensione costante anche in basso.','I',1),
('Lateral machine','Deltoidi laterali','Macchina','3x12','Isolamento stabile dei deltoidi laterali.','I',0),
('Reverse fly','Deltoidi posteriori','Manubri','3x12','Busto inclinato, apri le braccia senza slanciare.','I',0),
('Face pull','Deltoidi posteriori','Cavi','3x15','Corda all’altezza del viso, gomiti alti.','I',0),
('Reverse pec deck','Deltoidi posteriori','Macchina','3x12','Isola i deltoidi posteriori.','I',0),
('Curl bilanciere EZ','Bicipiti','Bilanciere','3x8','Gomiti fermi lungo i fianchi.','I',0),
('Curl manubri alternato','Bicipiti','Manubri','3x10','Supina il polso durante la salita.','I',0),
('Curl su panca inclinata','Bicipiti (capo lungo)','Manubri','3x10','Braccia dietro il busto: massimo allungamento.','I',0),
('Bayesian curl ai cavi','Bicipiti (capo lungo)','Cavi','3x12','Di spalle al cavo, braccio dietro il corpo.','I',1),
('Spider curl','Bicipiti (capo breve)','Manubri','3x8','Petto sulla panca inclinata, braccia davanti al busto.','I',0),
('Curl alla Scott','Bicipiti (capo breve)','Bilanciere','3x8','Gomiti poggiati, non estendere del tutto in basso.','I',0),
('Hammer curl','Brachiale','Manubri','3x10','Presa neutra: brachiale e avambraccio.','I',0),
('Curl concentrato','Bicipiti','Manubri','3x12','Gomito sulla coscia, picco di contrazione.','I',1),
('Chin-up','Bicipiti','Sbarra','3xMAX','Presa supina, lavorano anche i dorsali.','M',0),
('Skull breaker','Tricipiti','Bilanciere','3x8','Bilanciere verso la fronte o oltre la testa.','I',0),
('Pushdown alla corda','Tricipiti','Cavi','3x10','Gomiti fermi, apri la corda in basso.','I',0),
('Single pushdown','Tricipiti','Cavi','3x10','Un braccio alla volta, più controllo.','I',1),
('Overhead extension','Tricipiti (capo lungo)','Cavi','3x12','Braccia sopra la testa: allunga il capo lungo.','I',0),
('French press manubrio','Tricipiti','Manubri','3x10','Da seduto, gomiti stretti.','I',0),
('Dip alle parallele (tricipiti)','Tricipiti','Corpo libero','3x8','Busto dritto, gomiti indietro.','M',0),
('Kickback ai cavi','Tricipiti','Cavi','3x12','Estensione completa del gomito.','I',1),
('Panca presa stretta','Tricipiti','Bilanciere','3x8','Mani a larghezza spalle.','M',0),
('Wrist curl','Avambracci','Manubri','3x15','Avambracci poggiati, escursione completa.','S',0),
('Reverse wrist curl','Avambracci','Manubri','3x15','Palmi in basso, carico leggero.','S',0),
('Reverse curl','Avambracci','Bilanciere','3x10','Presa prona: brachioradiale.','S',0),
('Farmer walk','Avambracci','Manubri','3x30s','Cammina con carico pesante e presa salda.','S',0),
('Serratus punch','Dentato','Manubri','3x12','Da sdraiato, spingi il manubrio verso il soffitto.','S',0),
('Push-up plus','Dentato','Corpo libero','3x12','Allarga le scapole in alto.','S',0),
('Cable crunch','Addome','Cavi','3x12','Fletti la colonna, non solo le anche.','S',0),
('Leg raises','Addome','Corpo libero','3x12','Bacino inclinato a fine movimento.','S',0),
('Dragon flag','Addome','Corpo libero','3xMAX','Molto intenso: parti dalla sola fase eccentrica.','S',0),
('Plank','Addome','Corpo libero','3x45s','Corpo in linea, glutei contratti.','S',0),
('Ab wheel','Addome','Corpo libero','3x10','Schiena neutra, non cedere in lombare.','S',0),
('Pallof press','Addome','Cavi','3x12','Anti-rotazione: resisti alla trazione del cavo.','S',1),
('Hyperext','Lombari','Corpo libero','3x12','Sali fino alla linea, senza iperestendere.','I',0),
('Good morning','Lombari','Bilanciere','3x10','Cerniera dell’anca con schiena neutra.','M',0),
('Superman','Lombari','Corpo libero','3x12','Pausa di un secondo in alto.','S',0),
('Hack squat','Quadricipiti','Macchina','4x8','Scendi in profondità, schiena ben appoggiata.','H',0),
('Squat bilanciere','Quadricipiti','Bilanciere','4x6','Esercizio base per le gambe.','H',0),
('Front squat','Quadricipiti','Bilanciere','4x6','Busto più verticale, più quadricipiti.','H',0),
('Leg press','Quadricipiti','Macchina','4x10','Scendi finché il bacino resta appoggiato.','H',0),
('Leg extension','Quadricipiti','Macchina','3x12','Schienale reclinato: il retto femorale lavora più allungato.','I',0),
('Affondi camminati','Quadricipiti','Manubri','3x10','Passo lungo per coinvolgere di più i glutei.','M',0),
('Bulgarian split squat','Quadricipiti','Manubri','3x8','Piede dietro appoggiato su una panca.','M',1),
('Sissy squat','Quadricipiti','Corpo libero','3x10','Allunga il retto femorale.','I',0),
('Seated leg curl','Femorali','Macchina','3x10','Da seduti i femorali sono più allungati.','I',0),
('Lying leg curl','Femorali','Macchina','3x10','Bacino ben aderente alla panca.','I',0),
('Romanian deadlift','Femorali','Bilanciere','4x6','Cerniera dell’anca, bilanciere vicino alle gambe.','H',0),
('Stacco a gambe tese','Femorali','Manubri','3x8','Gambe quasi tese: più glutei e meno semitendinoso del rumeno.','M',0),
('Nordic curl','Femorali','Corpo libero','3xMAX','Scendi lentamente, aiutati con le mani.','I',0),
('Hip thrust','Glutei','Bilanciere','4x8','Schiena sulla panca, pausa in alto, mento verso il petto.','M',0),
('Abductor machine','Glutei','Macchina','3x15','Lavora il medio gluteo.','I',0),
('Affondi indietro','Glutei','Manubri','3x10','Busto leggermente in avanti.','M',1),
('Glute bridge','Glutei','Corpo libero','3x12','Spingi sui talloni, contrai in alto.','I',0),
('Cable kickback glutei','Glutei','Cavi','3x12','Non inarcare la schiena.','I',1),
('Step-up','Glutei','Manubri','3x10','Panca alta, spingi con il tallone.','M',1),
('Adductor machine','Adduttori','Macchina','3x12','Chiudi lentamente e controlla l’apertura.','I',0),
('Copenhagen plank','Adduttori','Corpo libero','3x20s','Gamba superiore appoggiata su una panca.','S',1),
('Squat sumo','Adduttori','Manubri','3x10','Piedi larghi, punte in fuori.','M',0),
('Calf in piedi','Polpacci','Macchina','3x12','Gastrocnemio: ginocchia tese, pausa in basso.','S',0),
('Sitting calf','Polpacci','Macchina','3x15','Soleo: ginocchia piegate.','S',0),
('Calf alla leg press','Polpacci','Macchina','3x15','Spingi sulle punte con escursione completa.','S',0),
('Tibialis raise','Altro','Corpo libero','3x15','Per i tibiali, utile anche per le caviglie.','S',0),
]

# ---------------------------------------------------------------- esercizi nuovi
NUOVI = [
# Petto
('Panca inclinata bilanciere','Petto alto','Bilanciere','4x6-8','Panca a 30°, bilanciere verso la parte alta del petto.','H',0),
('Panca declinata bilanciere','Petto basso','Bilanciere','3x8','Panca declinata, scendi sulla parte bassa dello sterno.','M',0),
('Panca piana Smith','Petto','Multipower','3x8','Guida fissa: utile per spingere forte senza assistente.','M',0),
('Panca inclinata Smith','Petto alto','Multipower','3x8','Panca a 30° sotto il bilanciere guidato.','M',0),
('Chest press inclinata macchina','Petto alto','Macchina','3x10','Spingi in alto e in avanti, scapole ferme.','M',0),
('Chest press a un braccio','Petto','Macchina','3x10','Un braccio alla volta, busto fermo sul sedile.','M',1),
('Croci manubri panca piana','Petto','Manubri','3x12','Gomiti morbidi, apri finché senti l’allungamento.','I',0),
('Croci manubri panca inclinata','Petto alto','Manubri','3x12','Panca a 30°, apri e chiudi ad arco.','I',0),
('Croci ai cavi a metà altezza','Petto','Cavi','3x12','Cavi all’altezza delle spalle, mani che si incontrano davanti.','I',0),
('Croce al cavo singolo','Petto','Cavi','3x12','Un braccio alla volta, porta la mano oltre la linea del corpo.','I',1),
('Svend press','Petto','Manubri','3x12','Disco o manubrio stretto tra i palmi, spingi avanti.','I',0),
('Push-up declinati','Petto alto','Corpo libero','3xMAX','Piedi rialzati: più lavoro per la parte alta.','I',0),
('Push-up inclinati','Petto basso','Corpo libero','3xMAX','Mani su una panca: più facile, utile per iniziare.','I',0),
('Push-up presa larga','Petto','Corpo libero','3xMAX','Mani più larghe delle spalle, petto fino a terra.','I',0),
('Floor press manubri','Petto','Manubri','3x8','Da terra: i gomiti si fermano sul pavimento.','M',0),
('Pullover manubrio','Petto','Manubri','3x12','Sdraiato sulla panca, porta il manubrio dietro la testa e torna.','I',0),
('Chest press con elastico','Petto','Elastico','3x15','Elastico dietro la schiena, spingi in avanti.','I',0),
# Schiena
('Lat machine presa stretta','Schiena','Cavi','3x10','Triangolo o presa neutra, tira verso lo sterno.','M',0),
('Lat machine presa inversa','Schiena','Cavi','3x10','Presa supina, gomiti vicini al corpo.','M',0),
('Pulldown a braccia tese','Schiena','Cavi','3x12','Braccia quasi tese, spingi la barra verso le cosce.','I',0),
('Trazioni presa neutra','Schiena','Sbarra','3xMAX','Palmi uno verso l’altro, petto verso la sbarra.','M',0),
('Trazioni assistite','Schiena','Macchina','3x8','Con la macchina o un elastico che aiuta a salire.','M',0),
('Trazioni negative','Schiena','Sbarra','3x5','Parti in alto e scendi in 4-5 secondi.','M',0),
('Rematore Pendlay','Schiena','Bilanciere','4x6','Bilanciere che riparte da terra a ogni ripetizione.','H',0),
('Rematore Yates','Schiena','Bilanciere','3x8','Busto più alto, presa supina, tira verso l’ombelico.','M',0),
('Rematore manubri su panca inclinata','Schiena','Manubri','3x10','Petto sulla panca: niente slancio, schiena protetta.','M',0),
('Rematore al cavo a un braccio','Schiena','Cavi','3x12','Cavo basso, tira il gomito verso l’anca.','M',1),
('Rematore macchina','Schiena','Macchina','3x10','Petto sul cuscino, tira i gomiti indietro.','M',0),
('Rematore macchina a un braccio','Schiena','Macchina','3x10','Un lato alla volta, ruota leggermente il busto.','M',1),
('Seal row','Schiena','Bilanciere','3x8','Sdraiato prono su panca alta, tira senza aiutarti con le gambe.','M',0),
('Rematore inverso','Schiena','Corpo libero','3xMAX','Sotto una sbarra bassa, corpo rigido, tira il petto alla sbarra.','M',0),
('Meadows row','Schiena','Bilanciere','3x10','Bilanciere in un angolo, un braccio alla volta.','M',1),
('Rematore con elastico','Schiena','Elastico','3x15','Elastico ai piedi o a un appoggio, tira i gomiti indietro.','I',0),
('Stacco da terra','Schiena','Bilanciere','3x5','Bilanciere vicino alle tibie, spingi il pavimento con le gambe.','H',0),
('Rack pull','Schiena','Bilanciere','3x5','Stacco parziale dai fermi all’altezza delle ginocchia.','H',0),
('Pullover macchina','Schiena','Macchina','3x12','Gomiti sui cuscinetti, porta le braccia verso il basso.','I',0),
('Shrugs con bilanciere','Trapezio','Bilanciere','3x10','Solleva le spalle, pausa in alto.','S',0),
('Shrugs alla macchina','Trapezio','Macchina','3x12','Alla macchina, spalle verso le orecchie.','S',0),
('Kelso shrug','Trapezio','Manubri','3x12','Petto sulla panca inclinata, stringi le scapole indietro.','S',0),
('Tirata al mento con cavo','Trapezio','Cavi','3x12','Barra larga, porta i gomiti in alto e in fuori.','I',0),
# Spalle
('Arnold press','Deltoidi anteriori','Manubri','3x10','Parti con i palmi verso di te e ruota salendo.','M',0),
('Shoulder press macchina','Deltoidi anteriori','Macchina','3x10','Spingi sopra la testa senza staccare la schiena.','M',0),
('Lento avanti Smith','Deltoidi anteriori','Multipower','3x8','Da seduto, bilanciere guidato davanti al viso.','M',0),
('Landmine press','Deltoidi anteriori','Bilanciere','3x10','Bilanciere in un angolo, spingi in alto e in avanti.','M',1),
('Push press','Deltoidi anteriori','Bilanciere','4x5','Piccola spinta delle gambe per sollevare più peso.','H',0),
('Alzate frontali ai cavi','Deltoidi anteriori','Cavi','3x12','Cavo basso tra le gambe, sali fino alle spalle.','I',0),
('Pike push-up','Deltoidi anteriori','Corpo libero','3xMAX','Bacino in alto, testa verso terra tra le mani.','M',0),
('Alzate laterali sedute','Deltoidi laterali','Manubri','3x12','Da seduto per togliere lo slancio.','I',0),
('Alzate laterali su panca inclinata','Deltoidi laterali','Manubri','3x12','Sdraiato su un fianco sulla panca inclinata, un braccio alla volta.','I',1),
('Alzate laterali con elastico','Deltoidi laterali','Elastico','3x15','Elastico sotto i piedi, sali fino alle spalle.','I',0),
('Tirata al mento manubri','Deltoidi laterali','Manubri','3x12','Presa larga, gomiti più alti delle mani.','I',0),
('Y raise ai cavi','Deltoidi laterali','Cavi','3x12','Cavi incrociati dal basso, braccia a Y sopra la testa.','I',0),
('Reverse fly ai cavi','Deltoidi posteriori','Cavi','3x15','Cavi incrociati all’altezza delle spalle, apri le braccia.','I',0),
('Reverse fly su panca inclinata','Deltoidi posteriori','Manubri','3x12','Petto sulla panca, apri le braccia verso l’esterno.','I',0),
('Rematore alto al cavo','Deltoidi posteriori','Cavi','3x12','Corda al viso, gomiti alti e larghi.','I',0),
('Face pull con elastico','Deltoidi posteriori','Elastico','3x15','Elastico all’altezza del viso, tira verso la fronte.','I',0),
('Extrarotazione ai cavi','Deltoidi posteriori','Cavi','3x15','Gomito al fianco a 90°, ruota l’avambraccio all’esterno.','S',1),
# Bicipiti e brachiale
('Curl bilanciere dritto','Bicipiti','Bilanciere','3x8','Gomiti fermi, scendi del tutto.','I',0),
('Curl manubri simultaneo','Bicipiti','Manubri','3x10','Due braccia insieme, palmi in alto.','I',0),
('Curl ai cavi','Bicipiti','Cavi','3x12','Barra al cavo basso, gomiti fermi.','I',0),
('Curl al cavo singolo','Bicipiti','Cavi','3x12','Un braccio alla volta con la maniglia.','I',1),
('Curl alla macchina','Bicipiti','Macchina','3x12','Braccia sul cuscino, sali e scendi lento.','I',0),
('Curl con elastico','Bicipiti','Elastico','3x15','Elastico sotto i piedi, gomiti fermi.','I',0),
('Drag curl','Bicipiti (capo lungo)','Bilanciere','3x10','Il bilanciere sale strisciando sul busto, gomiti indietro.','I',0),
('Curl concentrato al cavo','Bicipiti (capo breve)','Cavi','3x12','Seduto, gomito sulla coscia, maniglia al cavo basso.','I',1),
('Curl Zottman','Brachiale','Manubri','3x10','Sali con i palmi in alto, scendi con i palmi in basso.','I',0),
('Hammer curl alla corda','Brachiale','Cavi','3x12','Corda al cavo basso, presa neutra.','I',0),
('Cross body hammer curl','Brachiale','Manubri','3x10','Porta il manubrio verso la spalla opposta.','I',0),
# Tricipiti
('Pushdown barra dritta','Tricipiti','Cavi','3x10','Barra al cavo alto, gomiti fermi ai fianchi.','I',0),
('Pushdown presa inversa','Tricipiti','Cavi','3x12','Presa supina, distendi fino in fondo.','I',0),
('Overhead extension manubrio a un braccio','Tricipiti (capo lungo)','Manubri','3x10','Gomito verso il soffitto, scendi dietro la testa.','I',1),
('Overhead extension con elastico','Tricipiti (capo lungo)','Elastico','3x15','Elastico dietro la schiena, distendi sopra la testa.','I',0),
('Skull breaker manubri','Tricipiti','Manubri','3x10','Presa neutra, scendi ai lati della testa.','I',0),
('JM press','Tricipiti','Bilanciere','3x8','A metà tra panca stretta e skull breaker.','M',0),
('Kickback manubrio','Tricipiti','Manubri','3x12','Busto inclinato, braccio parallelo al busto, distendi.','I',1),
('Dip alla panca','Tricipiti','Corpo libero','3xMAX','Mani sulla panca dietro di te, scendi piegando i gomiti.','I',0),
('Dip alla macchina','Tricipiti','Macchina','3x10','Busto dritto, spingi fino a distendere le braccia.','M',0),
('Push-up presa stretta','Tricipiti','Corpo libero','3xMAX','Mani sotto il petto, gomiti stretti al corpo.','I',0),
('Tricipiti alla macchina','Tricipiti','Macchina','3x12','Gomiti sul cuscino, distendi fino in fondo.','I',0),
# Avambracci
('Wrist curl dietro la schiena','Avambracci','Bilanciere','3x15','Bilanciere dietro di te, chiudi i polsi verso l’alto.','S',0),
('Wrist roller','Avambracci','Altro','3x2','Arrotola e srotola la corda con il peso.','S',0),
('Appeso alla sbarra','Avambracci','Sbarra','3x30s','Appeso a braccia tese, presa salda.','S',0),
('Pinch grip con dischi','Avambracci','Altro','3x30s','Stringi due dischi lisci tra pollice e dita.','S',0),
('Suitcase carry','Avambracci','Manubri','3x30s per lato','Un manubrio solo, cammina senza piegarti di lato.','S',1),
# Dentato e core
('Serratus al cavo','Dentato','Cavi','3x12','Spingi il cavo in avanti allontanando la scapola.','S',1),
('Wall slide con foam roller','Dentato','Corpo libero','3x10','Avambracci sul rullo contro il muro, sali allontanando le scapole.','S',0),
('Crunch','Addome','Corpo libero','3x15','Solleva le spalle arrotolando la schiena.','S',0),
('Crunch inverso','Addome','Corpo libero','3x12','Porta le ginocchia al petto staccando il bacino.','S',0),
('Crunch alla macchina','Addome','Macchina','3x12','Arrotola la schiena contro la resistenza.','S',0),
('Hanging knee raise','Addome','Sbarra','3x12','Appeso alla sbarra, porta le ginocchia al petto.','S',0),
('Toes to bar','Addome','Sbarra','3xMAX','Appeso, porta le punte dei piedi alla sbarra.','S',0),
('Leg raises alla sedia romana','Addome','Corpo libero','3x12','Avambracci sui cuscini, sali con le gambe.','S',0),
('Russian twist','Addome','Corpo libero','3x20','Seduto, busto inclinato, ruota da un lato all’altro.','S',0),
('Woodchopper ai cavi','Addome','Cavi','3x12','Dall’alto verso il basso in diagonale, ruota il busto.','S',1),
('Plank laterale','Addome','Corpo libero','3x30s per lato','Gomito sotto la spalla, bacino alto.','S',1),
('Hollow hold','Addome','Corpo libero','3x30s','Schiena a terra, gambe e spalle sollevate.','S',0),
('Dead bug con peso','Addome','Manubri','3x8 per lato','Schiena a terra, allunga braccio e gamba opposti.','S',0),
('Mountain climber','Addome','Corpo libero','3x30s','In plank, porta le ginocchia al petto alternando.','S',0),
('Ab wheel in ginocchio','Addome','Altro','3x10','Rotola in avanti senza inarcare la schiena.','S',0),
('Bicicletta','Addome','Corpo libero','3x20','Gomito verso il ginocchio opposto, alternando.','S',0),
('Plank con tocco della spalla','Addome','Corpo libero','3x20','In plank alto, tocca la spalla opposta senza ruotare il bacino.','S',0),
('Iperestensioni inverse','Lombari','Macchina','3x12','Busto fermo sulla panca, sollevi le gambe.','I',0),
('Bird dog con peso','Lombari','Corpo libero','3x8 per lato','In quadrupedia, allunga braccio e gamba opposti.','S',0),
('Back extension 45° con peso','Lombari','Corpo libero','3x12','Disco al petto, sali fino all’allineamento.','I',0),
# Quadricipiti
('Squat Smith','Quadricipiti','Multipower','4x8','Piedi leggermente avanti, scendi controllato.','H',0),
('Goblet squat','Quadricipiti','Manubri','3x10','Manubrio al petto, gomiti tra le ginocchia.','M',0),
('Squat con kettlebell','Quadricipiti','Kettlebell','3x12','Kettlebell al petto, busto dritto.','M',0),
('Pendulum squat','Quadricipiti','Macchina','3x10','Scendi profondo, spingi con tutto il piede.','H',0),
('Belt squat','Quadricipiti','Macchina','3x10','Carico alla cintura: gambe senza peso sulla schiena.','H',0),
('Leg press a un piede','Quadricipiti','Macchina','3x10','Un piede al centro della pedana.','M',1),
('Leg extension a una gamba','Quadricipiti','Macchina','3x12','Una gamba alla volta, pausa in alto.','I',1),
('Affondi in avanti','Quadricipiti','Manubri','3x10','Passo avanti, torna spingendo con il tallone.','M',1),
('Affondi statici','Quadricipiti','Manubri','3x10','Piedi fermi, scendi e sali sul posto.','M',1),
('Affondi al Smith','Quadricipiti','Multipower','3x10','Bilanciere guidato, passo lungo.','M',1),
('Squat a corpo libero','Quadricipiti','Corpo libero','3x15','Scendi profondo, talloni a terra.','I',0),
('Pistol squat','Quadricipiti','Corpo libero','3xMAX','Squat su una gamba, l’altra tesa in avanti.','M',1),
('Wall sit','Quadricipiti','Corpo libero','3x45s','Schiena al muro, cosce parallele a terra.','S',0),
('Step-up frontale alto','Quadricipiti','Manubri','3x10','Gradino alto, spingi con la gamba davanti.','M',1),
('Spanish squat con elastico','Quadricipiti','Elastico','3x15','Elastico dietro le ginocchia, busto dritto, scendi.','I',0),
# Femorali
('Stacco rumeno manubri','Femorali','Manubri','3x10','Anche indietro, manubri vicini alle gambe.','M',0),
('Stacco rumeno a una gamba','Femorali','Manubri','3x8','Una gamba a terra, l’altra va indietro in linea con il busto.','M',1),
('Leg curl in piedi','Femorali','Macchina','3x12','Una gamba alla volta, bacino fermo.','I',1),
('Leg curl con fitball','Femorali','Altro','3x12','Talloni sulla palla, bacino alto, porta la palla verso di te.','I',0),
('Glute ham raise','Femorali','Macchina','3x8','Alla panca GHR, scendi e risali con i femorali.','M',0),
('Kettlebell swing','Femorali','Kettlebell','3x15','Spinta delle anche, braccia rilassate.','M',0),
('Stacco con trap bar','Femorali','Bilanciere','3x6','Bilanciere esagonale, maniglie ai fianchi.','H',0),
('Leg curl con elastico','Femorali','Elastico','3x15','Da prono, elastico alle caviglie, porta i talloni ai glutei.','I',0),
# Glutei
('Hip thrust macchina','Glutei','Macchina','3x10','Spingi con i talloni, pausa in alto.','M',0),
('Hip thrust Smith','Glutei','Multipower','3x10','Bilanciere guidato sul bacino.','M',0),
('Hip thrust a una gamba','Glutei','Corpo libero','3x12','Schiena sulla panca, spingi con una gamba sola.','I',1),
('Glute bridge con bilanciere','Glutei','Bilanciere','3x10','Da terra, bilanciere sul bacino.','M',0),
('Pull-through al cavo','Glutei','Cavi','3x12','Di spalle al cavo basso, porta le anche avanti.','I',0),
('Kickback alla macchina','Glutei','Macchina','3x12','Spingi la gamba indietro senza inarcare la schiena.','I',1),
('Abduzioni ai cavi','Glutei','Cavi','3x15','Cavigliera al cavo basso, porta la gamba di lato.','I',1),
('Abduzioni con elastico','Glutei','Elastico','3x20','Elastico sopra le ginocchia, apri da seduto.','I',0),
('Frog pump','Glutei','Corpo libero','3x20','Piante dei piedi unite, ginocchia aperte, solleva il bacino.','I',0),
('Affondi laterali','Glutei','Manubri','3x10','Passo di lato, siediti sull’anca della gamba piegata.','M',1),
('Curtsy lunge','Glutei','Manubri','3x10','Passo indietro e incrociato, come un inchino.','M',1),
('Monster walk','Glutei','Elastico','3x12 passi','Elastico alle caviglie, passi larghi in avanti.','S',0),
('Reverse hyper ai cavi','Glutei','Cavi','3x12','Busto inclinato, porta la gamba tesa indietro.','I',1),
# Adduttori
('Adduzioni ai cavi','Adduttori','Cavi','3x15','Cavigliera al cavo basso, porta la gamba verso l’interno.','I',1),
('Adduzioni con elastico','Adduttori','Elastico','3x20','Elastico alla caviglia, gamba verso l’interno.','I',1),
('Cossack squat con peso','Adduttori','Kettlebell','3x8 per lato','Peso al petto, scendi su un lato tenendo l’altra gamba tesa.','M',0),
('Adduzioni a terra','Adduttori','Corpo libero','3x15','Sdraiato su un fianco, solleva la gamba sotto.','S',1),
('Squeeze con pallone','Adduttori','Altro','3x20s','Sdraiato, ginocchia piegate, stringi un pallone tra le ginocchia.','S',0),
# Polpacci
('Calf al Smith','Polpacci','Multipower','3x12','Punte su un rialzo, sali del tutto.','S',0),
('Calf su gradino a una gamba','Polpacci','Corpo libero','3x15','Un piede sul gradino, scendi e sali del tutto.','S',1),
('Calf con manubri','Polpacci','Manubri','3x15','Manubri in mano, punte su un rialzo.','S',0),
('Donkey calf','Polpacci','Macchina','3x15','Busto in avanti, ginocchia tese.','S',0),
('Calf seduto con manubri','Polpacci','Manubri','3x20','Manubri sulle ginocchia, punte su un rialzo.','S',0),
('Saltelli sul posto','Polpacci','Corpo libero','3x30s','Salti piccoli e veloci sulle punte.','S',0),
# Kettlebell e total body
('Turkish get-up','Altro','Kettlebell','3x2 per lato','Da sdraiato ad in piedi tenendo la kettlebell sopra la testa.','M',1),
('Kettlebell clean','Altro','Kettlebell','3x8','Porta la kettlebell alla spalla con la spinta delle anche.','M',1),
('Kettlebell snatch','Altro','Kettlebell','3x8','Dalla spinta delle anche fino sopra la testa in un solo movimento.','M',1),
('Thruster','Altro','Bilanciere','3x10','Front squat che termina con la spinta sopra la testa.','H',0),
('Burpee','Altro','Corpo libero','3x12','Piegamento, salto con i piedi alle mani e salto in alto.','I',0),
('Sled push','Altro','Altro','4x20m','Spingi la slitta con passi corti e busto inclinato.','M',0),
('Battle rope','Altro','Altro','4x30s','Onde alternate con le corde, ginocchia morbide.','I',0),
('Box jump','Quadricipiti','Corpo libero','4x5','Salta sul box e atterra morbido, scendi camminando.','M',0),
('Clean con bilanciere','Altro','Bilanciere','5x3','Dal pavimento alle spalle con un’esplosione delle anche.','H',0),
('Kettlebell goblet lunge','Quadricipiti','Kettlebell','3x10','Kettlebell al petto, passo indietro alternato.','M',1),
('Kettlebell rematore','Schiena','Kettlebell','3x10','Busto inclinato, tira la kettlebell verso l’anca.','M',1),
('Kettlebell press','Deltoidi anteriori','Kettlebell','3x8','Dalla spalla sopra la testa, polso dritto.','M',1),
('Windmill con kettlebell','Addome','Kettlebell','3x6 per lato','Kettlebell sopra la testa, piegati di lato verso il piede opposto.','S',1),
# esercizi al multipower (bilanciere guidato): stessi muscoli dell'esercizio libero corrispondente
('Panca declinata al multipower','Petto basso','Multipower','3x8','Panca declinata sotto il bilanciere guidato, scendi al petto basso.','M',0),
('Panca presa stretta al multipower','Tricipiti','Multipower','3x8','Mani alla larghezza delle spalle, gomiti vicini al busto.','M',0),
('Rematore al multipower','Schiena','Multipower','3x10','Busto a 45°, tira il bilanciere guidato verso l’ombelico.','M',0),
('Stacco rumeno al multipower','Femorali','Multipower','3x10','Anche indietro, bilanciere guidato vicino alle gambe.','M',0),
('Shrug al multipower','Trapezio','Multipower','3x12','Spalle verso le orecchie, pausa in alto.','S',0),
('Bulgarian split squat al multipower','Quadricipiti','Multipower','3x10','Piede dietro su una panca, bilanciere guidato sulle spalle.','M',1),
('Tirata al mento al multipower','Deltoidi laterali','Multipower','3x12','Presa larga, gomiti in alto fino al petto.','I',0),
]

# ---------------------------------------------------------------- mobilità
MOB_STORICI = [
('Open book','Colonna toracica','U','1x8 per lato','Sdraiato su un fianco, ruota il torace seguendo la mano.'),
('Cat-camel','Colonna toracica','UL','1x8','In quadrupedia alterna schiena arrotondata ed estesa.'),
('Thread the needle','Colonna toracica','U','1x8 per lato','In quadrupedia infila un braccio sotto l’altro e ruota.'),
('Estensioni toraciche su foam roller','Colonna toracica','U','1x10','Rullo sotto le scapole, estendi la parte alta della schiena.'),
('Wall slides','Spalle e scapole','U','1x10','Schiena e braccia al muro, fai scivolare le braccia in alto.'),
('Band pull-apart','Spalle e scapole','U','1x15','Elastico leggero, apri le braccia portando le scapole indietro.'),
('Extrarotazione con elastico','Spalle e scapole','U','1x12 per lato','Gomito al fianco a 90°, ruota l’avambraccio all’esterno.'),
('Scap push-up','Spalle e scapole','U','1x10','In plank, muovi solo le scapole.'),
('Shoulder dislocates con elastico','Spalle e scapole','U','1x10','Passa l’elastico da davanti a dietro con le braccia tese.'),
('Y-T-W raise prono','Spalle e scapole','U','1x6 per lettera','A pancia in giù, solleva le braccia a Y, T e W.'),
('Mobilità dei polsi','Polsi e gomiti','U','1x10 per direzione','Cerchi, flessione ed estensione del polso.'),
('Prayer stretch','Polsi e gomiti','U','2x20s','Palmi uniti davanti al petto, abbassa le mani.'),
('90/90 hip rotations','Anche','L','1x8 per lato','Da seduto, ginocchia a 90°, passa da un lato all’altro.'),
('World’s greatest stretch','Anche','L','1x5 per lato','Affondo profondo, ruota il busto e porta il braccio in alto.'),
('Couch stretch','Anche','L','2x30s per lato','Ginocchio a terra, piede dietro su un rialzo, anca in avanti.'),
('Cossack squat','Anche','L','1x6 per lato','Squat laterale profondo con l’altra gamba tesa.'),
('Hip airplane','Anche','L','1x5 per lato','Su una gamba, ruota il bacino aprendo l’anca.'),
('Deep squat hold','Anche','L','2x30s','Accosciata profonda, i gomiti spingono le ginocchia in fuori.'),
('Frog stretch','Anche','L','2x30s','In quadrupedia, ginocchia larghe, siediti indietro.'),
('Squat a corpo libero con pausa','Anche','L','1x8','Scendi in profondità, pausa di 2 secondi in basso.'),
('Knee-to-wall','Caviglie','L','1x10 per lato','Tallone a terra, porta il ginocchio al muro.'),
('Ankle circles','Caviglie','L','1x10 per direzione','Cerchi lenti della caviglia.'),
('Glute bridge','Core e bacino','L','1x12','Spingi i talloni, bacino in alto.'),
('Clamshell con elastico','Core e bacino','L','1x15 per lato','Sul fianco, apri il ginocchio contro l’elastico.'),
('Dead bug','Core e bacino','UL','1x8 per lato','Sulla schiena, muovi braccio e gamba opposti con la lombare aderente.'),
('Bird dog','Core e bacino','UL','1x8 per lato','In quadrupedia, estendi braccio e gamba opposti.'),
('Leg swings','Core e bacino','L','1x10 per lato','Oscilla la gamba avanti-indietro e di lato.'),
('Chin tucks','Collo','U','1x10','Ritrai il mento senza inclinare la testa.'),
('Rotazioni del collo controllate','Collo','U','1x5 per lato','Ruota lentamente la testa tenendo le spalle rilassate.'),
]
MOB_NUOVI = [
('Sleeper stretch','Spalle e scapole','U','2x30s per lato','Su un fianco, braccio a 90°, spingi delicatamente la mano verso terra.'),
('Cross body stretch','Spalle e scapole','U','2x30s per lato','Porta il braccio teso davanti al petto e tiralo con l’altro.'),
('Pec stretch al muro','Spalle e scapole','U','2x30s per lato','Avambraccio al muro, ruota il busto dalla parte opposta.'),
('Lat stretch alla panca','Spalle e scapole','U','2x30s','In ginocchio, gomiti sulla panca, porta il petto verso terra.'),
('Scapular CARs','Spalle e scapole','U','1x5 per direzione','Cerchi lenti e ampi con le scapole.'),
('Shoulder CARs','Spalle e scapole','U','1x5 per lato','Cerchi lenti con il braccio teso, busto fermo.'),
('Dead hang','Spalle e scapole','U','2x30s','Appeso alla sbarra, lascia allungare spalle e dorsali.'),
('Rotazioni toraciche in quadrupedia','Colonna toracica','U','1x8 per lato','Mano dietro la testa, ruota il gomito verso il soffitto.'),
('Child’s pose','Colonna toracica','UL','2x30s','Seduto sui talloni, braccia avanti, petto verso terra.'),
('Rotazioni del busto seduto','Colonna toracica','U','1x10 per lato','Seduto, bastone sulle spalle, ruota il busto.'),
('Cobra','Colonna toracica','UL','1x10','Da prono, solleva il petto spingendo con le mani.'),
('Stretching flessori del polso','Polsi e gomiti','U','2x20s per lato','Braccio teso, palmo in alto, tira le dita verso di te.'),
('Stretching estensori del polso','Polsi e gomiti','U','2x20s per lato','Braccio teso, palmo in basso, piega il polso.'),
('Pronazione e supinazione con peso','Polsi e gomiti','U','1x10 per lato','Avambraccio appoggiato, ruota un manubrio leggero.'),
('Pigeon stretch','Anche','L','2x30s per lato','Gamba davanti piegata, gamba dietro tesa, busto in avanti.'),
('Stretching flessori dell’anca','Anche','L','2x30s per lato','Affondo con il ginocchio a terra, bacino avanti.'),
('Hip CARs','Anche','L','1x5 per lato','In quadrupedia, cerchi lenti e ampi con il ginocchio.'),
('Butterfly stretch','Anche','L','2x30s','Seduto, piante dei piedi unite, ginocchia verso terra.'),
('Stretching femorali in piedi','Anche','L','2x30s per lato','Tallone su un rialzo, busto in avanti a schiena dritta.'),
('Stretching adduttori laterale','Anche','L','2x30s per lato','Gambe larghe, piega un ginocchio e scendi di lato.'),
('Squat to stand','Anche','L','1x8','Prendi le punte dei piedi, scendi in squat e risali allungando.'),
('Spiderman lunge','Anche','L','1x5 per lato','Affondo profondo con la mano dentro il piede davanti.'),
('Stretching polpacci al muro','Caviglie','L','2x30s per lato','Mani al muro, gamba dietro tesa, tallone a terra.'),
('Stretching soleo','Caviglie','L','2x30s per lato','Come lo stretching al muro ma con il ginocchio piegato.'),
('Ankle CARs','Caviglie','L','1x5 per direzione','Cerchi lenti con la caviglia sollevata.'),
('Tibialis stretch in ginocchio','Caviglie','L','2x30s','Seduto sui talloni con i dorsi dei piedi a terra.'),
('Pelvic tilt','Core e bacino','L','1x10','Schiena a terra, alterna bacino in avanti e indietro.'),
('Rotazioni del bacino in piedi','Core e bacino','L','1x10 per direzione','Mani sui fianchi, cerchi ampi con il bacino.'),
('Fire hydrant','Core e bacino','L','1x10 per lato','In quadrupedia, solleva il ginocchio di lato.'),
('Stretching lombare a ginocchia al petto','Core e bacino','L','2x30s','Sdraiato, abbraccia le ginocchia al petto.'),
('Stretching dei trapezi','Collo','U','2x20s per lato','Inclina la testa di lato e aiutati con la mano.'),
('Stretching elevatore della scapola','Collo','U','2x20s per lato','Porta il naso verso l’ascella e tira dolcemente.'),
]

# ---------------------------------------------------------------- mobilità: quando farla e come si fa
# tipo: «prima» = mobilità dinamica o attiva (riscaldamento), «dopo» = allungamento statico (defaticamento).
# Le tenute a tempo sono allungamenti, tranne quelle attive qui sotto.
MOB_TENUTE_ATTIVE = {'Deep squat hold', 'Dead hang'}
def mob_tipo(m):
    return 'dopo' if re.search(r'\d+\s*s\b', m[3]) and m[0] not in MOB_TENUTE_ATTIVE else 'prima'

# 2-3 indicazioni di esecuzione per ogni esercizio («Come si fa» nell'app)
MOB_PUNTI = {
'Open book': ['Ginocchia piegate a 90° e unite, una sopra l’altra.', 'Apri il braccio di sopra fino a terra dall’altro lato seguendo la mano con lo sguardo.', 'Le ginocchia restano ferme: ruota solo il torace.'],
'Cat-camel': ['Mani sotto le spalle, ginocchia sotto le anche.', 'Inspira estendendo la schiena, espira arrotondandola vertebra per vertebra.', 'Movimento lento, senza forzare la zona lombare.'],
'Thread the needle': ['Parti in quadrupedia.', 'Fai scivolare un braccio sotto il corpo fino ad appoggiare la spalla, poi riaprilo verso il soffitto.', 'Bacino fermo sopra le ginocchia.'],
'Estensioni toraciche su foam roller': ['Rullo sotto le scapole, mani dietro la testa, glutei a terra.', 'Estendi la parte alta della schiena sopra il rullo, poi torna.', 'Sposta il rullo di qualche centimetro; non scendere sulla zona lombare.'],
'Wall slides': ['Talloni, glutei, schiena e testa vicino al muro.', 'Braccia a W contro il muro, falle salire a Y senza staccarle.', 'Coste basse: non inarcare la schiena.'],
'Band pull-apart': ['Braccia tese davanti, elastico leggero all’altezza delle spalle.', 'Apri le braccia avvicinando le scapole.', 'Spalle basse, lontane dalle orecchie.'],
'Extrarotazione con elastico': ['Gomito attaccato al fianco, piegato a 90°.', 'Ruota l’avambraccio verso l’esterno senza staccare il gomito.', 'Torna lentamente, carico leggero.'],
'Scap push-up': ['Posizione di plank a braccia tese.', 'Lascia scendere il petto tra le scapole, poi spingi il pavimento lontano.', 'Le braccia restano tese: si muovono solo le scapole.'],
'Shoulder dislocates con elastico': ['Impugnatura larga, braccia tese.', 'Porta l’elastico sopra la testa e dietro, poi torna davanti.', 'Se le braccia si piegano, allarga la presa.'],
'Y-T-W raise prono': ['A pancia in giù, fronte appoggiata.', 'Solleva le braccia a Y, poi a T, poi a W, pollici in alto.', 'Pausa di un secondo in alto, collo rilassato.'],
'Mobilità dei polsi': ['Fai cerchi lenti nei due sensi.', 'Poi flessione ed estensione, anche a mani a terra in quadrupedia.', 'Senza dolore: aumenta l’ampiezza poco alla volta.'],
'Prayer stretch': ['Palmi uniti davanti al petto, gomiti larghi.', 'Abbassa le mani tenendo i palmi a contatto.', 'Respira e resta dove senti un allungamento leggero.'],
'90/90 hip rotations': ['Da seduto, una gamba davanti e una di lato, entrambe a 90°.', 'Ruota le ginocchia dall’altra parte, aiutandoti con le mani se serve.', 'Busto alto, movimento lento.'],
'World’s greatest stretch': ['Fai un affondo lungo e porta la mano interna a terra.', 'Abbassa il gomito verso il piede davanti, poi ruota il braccio verso il soffitto.', 'Ginocchio dietro teso o appoggiato.'],
'Couch stretch': ['Ginocchio a terra vicino al muro o alla panca, piede dietro sollevato.', 'Stringi i glutei e porta il bacino in avanti.', 'Busto alto; se è troppo, allontana il ginocchio.'],
'Cossack squat': ['Gambe molto larghe, punte leggermente in fuori.', 'Scendi su una gamba tenendo l’altra tesa, punta verso l’alto.', 'Tallone a terra, petto alto.'],
'Hip airplane': ['In piedi su una gamba, busto inclinato in avanti.', 'Ruota il bacino aprendolo verso l’esterno, poi chiudilo.', 'Appoggiati a qualcosa se serve equilibrio.'],
'Deep squat hold': ['Scendi in accosciata profonda, talloni a terra.', 'I gomiti spingono le ginocchia in fuori.', 'Respira con calma; puoi tenerti a un appoggio.'],
'Frog stretch': ['In quadrupedia allarga le ginocchia, piedi in linea con le ginocchia.', 'Porta il bacino indietro piano.', 'Schiena neutra, senza rimbalzi.'],
'Squat a corpo libero con pausa': ['Piedi alla larghezza delle spalle.', 'Scendi in profondità e fai 2 secondi di pausa in basso.', 'Ginocchia in linea con le punte.'],
'Knee-to-wall': ['Piede a un palmo dal muro, tallone a terra.', 'Porta il ginocchio a toccare il muro sopra le dita.', 'Se ci arrivi facilmente, allontana il piede.'],
'Ankle circles': ['Solleva un piede da terra.', 'Disegna cerchi ampi e lenti nei due sensi.', 'Muovi solo la caviglia.'],
'Glute bridge': ['Sulla schiena, piedi vicino ai glutei.', 'Spingi sui talloni e solleva il bacino stringendo i glutei.', 'Non inarcare la schiena in alto.'],
'Clamshell con elastico': ['Sul fianco, ginocchia piegate, elastico sopra le ginocchia.', 'Apri il ginocchio di sopra tenendo i piedi uniti.', 'Il bacino non ruota all’indietro.'],
'Dead bug': ['Sulla schiena, braccia in alto, ginocchia a 90°.', 'Allunga braccio e gamba opposti senza staccare la zona lombare.', 'Espira mentre allunghi.'],
'Bird dog': ['In quadrupedia, schiena neutra.', 'Allunga braccio e gamba opposti fino alla linea del corpo.', 'Il bacino non ruota: pausa di un secondo.'],
'Leg swings': ['Tieniti a un appoggio.', 'Oscilla la gamba avanti e indietro, poi di lato.', 'Ampiezza crescente, busto fermo.'],
'Chin tucks': ['Seduto o in piedi, sguardo avanti.', 'Porta il mento indietro, come a fare il doppio mento.', 'Tieni 2 secondi e rilascia.'],
'Rotazioni del collo controllate': ['Spalle basse e rilassate.', 'Ruota la testa lentamente da un lato all’altro.', 'Fermati prima del fastidio.'],
'Sleeper stretch': ['Sdraiato sul fianco, braccio di sotto davanti a 90°.', 'Con l’altra mano spingi piano il polso verso terra.', 'Allungamento leggero, mai dolore alla spalla.'],
'Cross body stretch': ['Braccio teso davanti al petto.', 'Tiralo verso di te con l’altra mano sopra il gomito.', 'Spalla bassa.'],
'Pec stretch al muro': ['Avambraccio sul muro, gomito all’altezza della spalla.', 'Ruota piano il busto dalla parte opposta.', 'Prova anche con il gomito più alto.'],
'Lat stretch alla panca': ['In ginocchio, gomiti sulla panca, mani unite.', 'Porta il bacino indietro e il petto verso terra.', 'Respira lungo nella schiena.'],
'Scapular CARs': ['Braccia lungo i fianchi.', 'Alza, porta indietro, abbassa e porta avanti le scapole in un cerchio.', 'Lento e ampio, senza muovere il collo.'],
'Shoulder CARs': ['In piedi, busto fermo e addome attivo.', 'Disegna il cerchio più ampio possibile con il braccio teso.', 'Lento: il busto non deve ruotare.'],
'Dead hang': ['Appeso alla sbarra, presa alla larghezza delle spalle.', 'Lascia allungare spalle e dorsali.', 'Scendi se senti fastidio alle spalle.'],
'Rotazioni toraciche in quadrupedia': ['In quadrupedia, una mano dietro la testa.', 'Porta il gomito verso il braccio a terra, poi verso il soffitto.', 'Segui il gomito con lo sguardo.'],
'Child’s pose': ['Seduto sui talloni, ginocchia un po’ larghe.', 'Braccia avanti, petto verso terra.', 'Respira lento e lascia andare la schiena.'],
'Rotazioni del busto seduto': ['Seduto con il bastone sulle spalle.', 'Ruota il busto da un lato all’altro.', 'Bacino fermo sulla sedia.'],
'Cobra': ['A pancia in giù, mani sotto le spalle.', 'Spingi e solleva il petto, bacino a terra.', 'Glutei rilassati, sali solo fin dove è comodo.'],
'Stretching flessori del polso': ['Braccio teso, palmo verso l’alto.', 'Tira le dita verso di te con l’altra mano.', 'Allungamento leggero.'],
'Stretching estensori del polso': ['Braccio teso, palmo verso il basso.', 'Piega il polso e spingi il dorso della mano verso di te.', 'Gomito disteso.'],
'Pronazione e supinazione con peso': ['Avambraccio appoggiato, manubrio leggero tenuto da un’estremità.', 'Ruota il palmo in alto e in basso.', 'Lento e controllato.'],
'Pigeon stretch': ['Gamba davanti piegata, gamba dietro tesa.', 'Bacino dritto, porta il busto in avanti.', 'Metti un cuscino sotto l’anca se serve.'],
'Stretching flessori dell’anca': ['Affondo con il ginocchio dietro a terra.', 'Stringi il gluteo e porta il bacino in avanti.', 'Busto alto.'],
'Hip CARs': ['In quadrupedia.', 'Solleva il ginocchio e disegna un cerchio ampio con l’anca.', 'Il resto del corpo resta fermo.'],
'Butterfly stretch': ['Seduto, piante dei piedi unite.', 'Lascia scendere le ginocchia verso terra.', 'Schiena dritta, puoi spingere piano con i gomiti.'],
'Stretching femorali in piedi': ['Tallone su un rialzo basso, gamba tesa.', 'Porta il busto in avanti a schiena dritta, piegandoti dalle anche.', 'Punta del piede verso l’alto.'],
'Stretching adduttori laterale': ['Gambe larghe, punte avanti.', 'Piega un ginocchio e scendi di lato.', 'L’altra gamba resta tesa.'],
'Squat to stand': ['Gambe tese, afferra le punte dei piedi.', 'Scendi in squat tenendo le punte, petto alto.', 'Risali stendendo le gambe senza lasciare le punte.'],
'Spiderman lunge': ['Affondo lungo, mano a terra dentro il piede davanti.', 'Abbassa il bacino verso terra.', 'Torna e cambia lato.'],
'Stretching polpacci al muro': ['Mani al muro, una gamba dietro tesa.', 'Tallone dietro a terra, porta il bacino verso il muro.', 'Punta del piede dritta.'],
'Stretching soleo': ['Come lo stretching al muro.', 'Piega il ginocchio dietro tenendo il tallone a terra.', 'Senti l’allungamento più in basso.'],
'Ankle CARs': ['Solleva un piede.', 'Disegna il cerchio più ampio possibile con la caviglia.', 'Lento, la gamba resta ferma.'],
'Tibialis stretch in ginocchio': ['Seduto sui talloni, dorsi dei piedi a terra.', 'Porta indietro il peso, puoi sollevare le ginocchia.', 'Fermati prima del fastidio.'],
'Pelvic tilt': ['Sulla schiena, ginocchia piegate.', 'Schiaccia la zona lombare a terra, poi inarcala leggermente.', 'Movimento piccolo, guidato dal bacino.'],
'Rotazioni del bacino in piedi': ['Mani sui fianchi, ginocchia morbide.', 'Disegna cerchi ampi con il bacino.', 'Spalle ferme.'],
'Fire hydrant': ['In quadrupedia.', 'Solleva il ginocchio di lato tenendolo piegato.', 'Il bacino non si inclina.'],
'Stretching lombare a ginocchia al petto': ['Sdraiato, abbraccia le ginocchia.', 'Portale verso il petto e lascia rilassare la schiena.', 'Respira lento.'],
'Stretching dei trapezi': ['Inclina la testa di lato.', 'Appoggia la mano sulla testa e aggiungi poco peso.', 'Spalla opposta bassa.'],
'Stretching elevatore della scapola': ['Ruota la testa e porta il naso verso l’ascella.', 'La mano accompagna la testa in basso.', 'Spalla opposta bassa.'],
}

# esercizi della scheda → mobilità più utile (consigli in base agli esercizi, non solo ai muscoli)
# re = parole nel nome dell'esercizio (minuscolo), no = parole che lo escludono, per = motivo mostrato nell'app
MOB_PER_ESERCIZIO = [
 {'per': 'lo squat e gli affondi', 're': r'squat|affond|lunge|hack|leg press|pressa|bulgar|step.?up|pistol|thruster', 'no': '',
  'mob': ['Knee-to-wall', '90/90 hip rotations', 'Deep squat hold', 'Squat a corpo libero con pausa']},
 {'per': 'gli stacchi', 're': r'stacc|deadlift|rdl|romanian|good morning|hip thrust|swing|clean|snatch', 'no': '',
  'mob': ['Hip airplane', 'Leg swings', 'Cat-camel', 'World’s greatest stretch']},
 {'per': 'le spinte sopra la testa', 're': r'lento|military|overhead|shoulder press|arnold|push press|kettlebell press|alzate frontali', 'no': '',
  'mob': ['Wall slides', 'Shoulder dislocates con elastico', 'Estensioni toraciche su foam roller', 'Open book']},
 {'per': 'trazioni e lat machine', 're': r'trazion|pull.?up|chin.?up|lat machine|pulldown|lat pull', 'no': '',
  'mob': ['Wall slides', 'Dead hang', 'Shoulder dislocates con elastico', 'Thread the needle']},
 {'per': 'le spinte di petto', 're': r'panca|bench|chest|croci|dip|piegament|push.?up|fly|pectoral', 'no': '',
  'mob': ['Band pull-apart', 'Scap push-up', 'Extrarotazione con elastico', 'Thread the needle']},
 {'per': 'i rematori', 're': r'rematore|row|pulley|face pull|scrollat|shrug', 'no': '',
  'mob': ['Scapular CARs', 'Rotazioni toraciche in quadrupedia', 'Cat-camel']},
 {'per': 'curl e braccia', 're': r'curl|french|skull|push.?down|kickback|estension[ei] sopra la testa|polso|wrist|farmer|hammer', 'no': r'leg|femoral|gamba|nordic|glute',
  'mob': ['Mobilità dei polsi', 'Pronazione e supinazione con peso']},
 {'per': 'polpacci e salti', 're': r'calf|polpacc|saltell|box jump|jump', 'no': '',
  'mob': ['Ankle circles', 'Knee-to-wall', 'Ankle CARs']},
 {'per': 'l’addome', 're': r'crunch|plank|addom|russian|leg raise|knee raise|ab wheel|windmill|turkish|hollow', 'no': '',
  'mob': ['Dead bug', 'Bird dog', 'Cat-camel']},
]

# ---------------------------------------------------------------- routine pronte (solo esercizi di mobilità qui sopra)
ROUTINE = [
('Riscaldamento parte alta','Prima di petto, schiena, spalle e braccia.','U',
 ['Cat-camel','Open book','Band pull-apart','Wall slides','Extrarotazione con elastico','Scap push-up','Mobilità dei polsi']),
('Riscaldamento parte bassa','Prima di gambe e glutei.','L',
 ['Leg swings','90/90 hip rotations','World’s greatest stretch','Knee-to-wall','Glute bridge','Squat a corpo libero con pausa']),
('Riscaldamento total body','Prima di un full body.','UL',
 ['Cat-camel','World’s greatest stretch','Band pull-apart','Leg swings','Scap push-up','Squat to stand','Dead bug']),
('Defaticamento parte alta','Dopo l’allenamento della parte alta: allunghi lenti.','U',
 ['Child’s pose','Pec stretch al muro','Lat stretch alla panca','Cross body stretch','Stretching dei trapezi']),
('Defaticamento parte bassa','Dopo l’allenamento delle gambe: allunghi lenti.','L',
 ['Couch stretch','Pigeon stretch','Stretching femorali in piedi','Butterfly stretch','Stretching polpacci al muro','Stretching lombare a ginocchia al petto']),
('10 minuti al mattino','Per sciogliersi appena svegli, senza attrezzi.','UL',
 ['Cat-camel','Child’s pose','Open book','Hip CARs','Deep squat hold','Shoulder CARs','Chin tucks']),
('Scrivania e postura','Pausa da seduti: collo, spalle e anche dopo ore al computer.','UL',
 ['Chin tucks','Stretching elevatore della scapola','Rotazioni del busto seduto','Pec stretch al muro','Stretching flessori dell’anca','Wall slides']),
]

# ---------------------------------------------------------------- muscoli secondari (proposta HyperResearch)
# tools/tassonomia-muscoli.json: per ogni esercizio i muscoli secondari e i cambi di muscolo principale.
# Nell'app ogni secondario vale mezza serie sulla zona della mappa a cui appartiene.
# Nomi cambiati (secondo studio, P4: nomi ambigui o in inglese). Il nome vecchio resta qui per sempre:
# l'app lo usa per aggiornare le schede salvate e per tenere insieme storico e record (stessa chiave di prima).
# Niente parentesi nei nomi nuovi: l'app le ignora nel confronto tra nomi.
RINOMINATI = {
    'Chest manubri': 'Panca piana manubri',
    'Chest manubri 45°': 'Panca inclinata manubri',
    'Dip alle parallele': 'Dip alle parallele busto inclinato',
    'Dip alle parallele (tricipiti)': 'Dip alle parallele busto dritto',
    'Kickback ai cavi': 'Kickback tricipiti ai cavi',
    'Kickback manubrio': 'Kickback tricipiti manubrio',
    'Cable kickback glutei': 'Kickback glutei ai cavi',
    'Kickback alla macchina': 'Kickback glutei alla macchina',
    'Reverse hyper ai cavi': 'Kickback glutei a busto inclinato',
    'Hyperext': 'Iperestensioni a 45°',
    'Back extension 45° con peso': 'Iperestensioni a 45° con peso',
    'Glute bridge': 'Glute bridge a terra',
    'Glute bridge con bilanciere': 'Glute bridge a terra con bilanciere',
    'Leg raises': 'Leg raise a terra',
    'Leg raises alla sedia romana': 'Knee raise alla sedia verticale',
    'Abductor machine': 'Macchina abduttori',
    'Adductor machine': 'Macchina adduttori',
    'French press manubrio': 'Estensione sopra la testa con manubrio',
    'Goblet squat': 'Goblet squat con manubrio',
    'Squat con kettlebell': 'Goblet squat con kettlebell',
    'Alzate laterali su panca inclinata': 'Alzata laterale sdraiato su un fianco',
    'Tibialis raise': 'Sollevamento delle punte',
    'Saltelli sul posto': 'Saltelli sulle punte',
    'Bicicletta': 'Crunch bicicletta',
    # multipower: in palestra in Italia si chiama così (Smith machine)
    'Panca piana Smith': 'Panca piana al multipower',
    'Panca inclinata Smith': 'Panca inclinata al multipower',
    'Lento avanti Smith': 'Lento avanti al multipower',
    'Squat Smith': 'Squat al multipower',
    'Affondi al Smith': 'Affondi al multipower',
    'Hip thrust Smith': 'Hip thrust al multipower',
    'Calf al Smith': 'Calf al multipower',
}
# muscoli dei nuovi esercizi al multipower: come l'esercizio libero corrispondente (stessi dati della ricerca)
TAX_COME = {
    'Panca declinata al multipower': 'Panca declinata bilanciere',
    'Panca presa stretta al multipower': 'Panca presa stretta',
    'Rematore al multipower': 'Rematore con bilanciere',
    'Stacco rumeno al multipower': 'Stacco rumeno manubri',
    'Shrug al multipower': 'Shrugs con bilanciere',
    'Bulgarian split squat al multipower': 'Bulgarian split squat',
    'Tirata al mento al multipower': 'Tirata al mento manubri',
}
RINOMINATI_INV = {v: k for k, v in RINOMINATI.items()}

ZONA_GRUPPO = {'petto': 'Petto', 'dorsali': 'Schiena', 'trapezio': 'Trapezio', 'dentato': 'Dentato',
 'bicipiti': 'Bicipiti', 'tricipiti': 'Tricipiti', 'avambracci': 'Avambracci', 'addome': 'Addome',
 'lombari': 'Lombari', 'glutei': 'Glutei', 'quadricipiti': 'Quadricipiti', 'femorali': 'Femorali',
 'adduttori': 'Adduttori', 'polpacci': 'Polpacci'}
# spalle: un capo per zona. La cuffia dei rotatori ha una sua etichetta e non conta più come deltoide
# posteriore (secondo studio, P1). Tibiali e flessori dell'anca non hanno ancora una zona sulla figura.
ZONA_SOTTO = {'delt_ant': 'Deltoidi anteriori', 'delt_lat': 'Deltoidi laterali', 'delt_post': 'Deltoidi posteriori',
 'cuffia': 'Cuffia dei rotatori', 'tibiale_ant': 'Tibiali'}

def carica_tassonomia():
    t = json.load(open(os.path.join(ROOT, 'tools', 'tassonomia-muscoli.json'), encoding='utf-8'))
    zona = dict(ZONA_GRUPPO)
    for g in t['gruppi']:
        for s in g['sotto_muscoli']:
            zona[s['id']] = ZONA_SOTTO.get(s['id'], ZONA_GRUPPO.get(g['id']))
    # cambi di muscolo principale: «Gruppo › Capo» della proposta → etichetta dell'app
    princ = {}
    for c in t['cambi']:
        a = c['a']
        if a in MUSCOLI: princ[c['nome']] = a; continue
        g, _, sm = a.partition(' › ')
        cand = [k for k, v in t['mappa_vecchie_etichette'].items() if v == a] or \
               [k for k, v in t['mappa_vecchie_etichette'].items() if v == g]
        if cand: princ[c['nome']] = cand[0]
        elif sm == 'Cuffia dei rotatori': princ[c['nome']] = 'Deltoidi posteriori'
        elif g in ('Spalle', 'Dorsali', 'Addome', 'Glutei', 'Quadricipiti'):
            princ[c['nome']] = {'Spalle': 'Deltoidi ' + ('laterali' if 'laterale' in sm else 'anteriori'),
                                'Dorsali': 'Schiena'}.get(g, g)
    sec, co = {}, {}
    for e in t['esercizi']:
        c = []
        for i in e.get('co_principale', []):
            v = zona.get(i)
            if v and v not in c: c.append(v)
        co[e['nome']] = c
        z = []
        for i in e.get('secondari', []):
            v = zona.get(i)
            if v and v not in z and v not in c: z.append(v)
        sec[e['nome']] = z
    # capi per la vista di dettaglio della mappa: [principale (sotto-muscolo o gruppo), co-principali, secondari]
    cap = {e['nome']: [e['sotto_muscolo'] or e['gruppo'], e.get('co_principale', []), e.get('secondari', [])] for e in t['esercizi']}
    for n, m in TAX_COME.items():
        for d in (princ, sec, co, cap):
            if m in d and n not in d: d[n] = d[m]
    return princ, sec, co, cap

def main():
    princ, sec, co, cap = carica_tassonomia()
    # la tassonomia può avere ancora il nome vecchio (si rigenera dal database): si cerca con il nuovo e poi con il vecchio
    def tx(d, n, dflt=None):
        return d[n] if n in d else d.get(RINOMINATI_INV.get(n, ''), dflt)
    sorgente = [(RINOMINATI.get(e[0], e[0]), *e[1:]) for e in [*STORICI, *NUOVI]]
    for v in RINOMINATI.values():
        if sum(1 for e in sorgente if e[0] == v) != 1: print('nome nuovo non trovato o doppio:', v); sys.exit(1)
    ex = [(e[0], tx(princ, e[0], e[1]), *e[2:]) for e in sorgente]
    # muscolo che aveva prima del cambio: l'app chiede se tenerlo negli esercizi delle schede già create
    vecchio = {e[0]: e[1] for e in sorgente if tx(princ, e[0], e[1]) != e[1]}
    grp = lambda m: 'Petto' if m.startswith('Petto') else 'Bicipiti' if m.startswith(('Bicipiti', 'Brachiale')) else 'Tricipiti' if m.startswith('Tricipiti') else m
    err = []
    names = collections.Counter(nk(e[0]) for e in ex)
    for n, c in names.items():
        if c > 1: err.append('esercizio doppio: ' + n)
    for e in ex:
        if e[1] not in MUSCOLI: err.append('muscolo sconosciuto: %s (%s)' % (e[1], e[0]))
        if e[5] not in REC: err.append('recupero sconosciuto: ' + e[0])
        if "'" in e[0]: err.append('apostrofo dritto nel nome: ' + e[0])
    mob = [*MOB_STORICI, *MOB_NUOVI]
    mn = collections.Counter(nk(m[0]) for m in mob)
    for n, c in mn.items():
        if c > 1: err.append('mobilità doppia: ' + n)
    for m in mob:
        if m[1] not in AREE: err.append('zona sconosciuta: %s (%s)' % (m[1], m[0]))
        if m[2] not in ('U', 'L', 'UL'): err.append('gruppo sconosciuto: ' + m[0])
    for m in mob:
        if m[0] not in MOB_PUNTI: err.append('mobilità senza «come si fa»: ' + m[0])
    for k in MOB_PUNTI:
        if nk(k) not in mn: err.append('come si fa per una mobilità che non c’è: ' + k)
    for x in MOB_PER_ESERCIZIO:
        for n in x['mob']:
            if nk(n) not in mn: err.append('mobilità per «%s» mancante: «%s»' % (x['per'], n))
    for r in ROUTINE:
        for n in r[3]:
            if nk(n) not in mn: err.append('routine «%s»: esercizio di mobilità mancante «%s»' % (r[0], n))
    if err:
        print('\n'.join(err)); sys.exit(1)
    out = {
        'versione': 1,
        'nota': 'Database di FitSup. rec = recupero consigliato in secondi; uni = 1 se si esegue un lato alla volta; co = altri muscoli principali (una serie piena ciascuno); sec = muscoli secondari (mezza serie ciascuno sulla mappa); prima = muscolo principale prima della revisione; rinominati = nome vecchio → nome nuovo (l’app aggiorna le schede e tiene lo storico sul nome vecchio); cap = [principale, co-principali, secondari] con gli id dei sotto-muscoli di tools/tassonomia-muscoli.json (vista di dettaglio della mappa). Generato da tools/db_build.py.',
        'esercizi': [{'nome': e[0], 'muscolo': e[1], 'attrezzo': e[2], 'serie': e[3], 'descrizione': e[4],
                      'rec': REC[e[5]], **({'uni': 1} if e[6] else {}),
                      **({'prima': o} if (o := vecchio.get(e[0])) else {}),
                      **({'co': c} if (c := [m for m in tx(co, e[0], []) if m != grp(e[1])]) else {}),
                      **({'sec': z} if (z := [m for m in tx(sec, e[0], []) if m != grp(e[1])]) else {}),
                      **({'cap': c} if (c := tx(cap, e[0])) else {})} for e in ex],
        'mobilita': [{'nome': m[0], 'zona': m[1], 'gruppo': m[2], 'dose': m[3], 'descrizione': m[4],
                      'tipo': mob_tipo(m), 'punti': MOB_PUNTI[m[0]]} for m in mob],
        'mobilita_per_esercizio': MOB_PER_ESERCIZIO,
        'rinominati': RINOMINATI,
        'routine': [{'nome': r[0], 'descrizione': r[1], 'gruppo': r[2], 'esercizi': r[3]} for r in ROUTINE],
    }
    path = os.path.join(ROOT, 'public', 'esercizi.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('esercizi', len(ex), '· mobilità', len(mob), '· routine', len(ROUTINE), '·', os.path.getsize(path), 'byte')
    print('per attrezzo', collections.Counter(e[2] for e in ex).most_common())
    print('unilaterali', sum(1 for e in ex if e[6]))
    print('cambi muscolo principale', princ)

def nk(s):
    return re.sub(r'\s+', ' ', s.lower().replace('’', '').replace("'", '')).strip()

if __name__ == '__main__':
    main()
