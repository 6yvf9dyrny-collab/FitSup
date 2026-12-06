/**
 * FitSup · versione corta del modulo «Il tuo parere» (dicembre 2026): 3 pagine al posto di 9.
 *
 * Le domande che restano vengono rinominate e spostate, mai ricreate: così il loro codice («entry»)
 * non cambia, l'app continua a mandarle e le risposte già arrivate restano nella stessa colonna del foglio.
 * Le domande tolte spariscono dal modulo, ma le loro colonne (con le vecchie risposte) restano nel foglio.
 *
 * Le pagine devono essere nello stesso ordine di quelle dell'app (PARQ in public/index.html):
 *   0 «Chi sei / Com'è FitSup»  1 «Le sezioni»  2 «Problemi»
 * perché l'app manda «pageHistory=0,1,2» e Google tiene solo le risposte delle pagine indicate.
 * Va eseguito PRIMA di pubblicare l'app con il questionario corto. Si esegue una volta sola.
 * Testo delle domande: tools/modulo-feedback-domande.txt
 */
function accorciaModulo() {
  var f = FormApp.openById('1uhy4Hh1BZ8plljAybEDsSdA1mjfYH3cjVmzlkE_Etys');
  var T = FormApp.ItemType;
  function trova(t) { return f.getItems().filter(function (i) { return i.getTitle() === t; })[0] || null; }
  if (trova('Le sezioni')) { Logger.log('Già accorciato: nessuna modifica.'); return; }

  // [titolo attuale, titolo nuovo (o null)]: nell'ordine finale del modulo
  var pag0 = [
    ['Su cosa usi FitSup?', null],
    ['Da quanto tempo la usi?', null],
    ['Nel complesso, quanto ti piace FitSup?', null],
    ['Quanto è facile da usare?', null],
    ['Quanto si legge bene sul telefono (testi, tasti, colori)?', null],
    ['Quanto consiglieresti FitSup a un amico che si allena?', null]
  ];
  var pag1 = [
    ['Quanto è comodo registrare le serie (chili, ripetizioni, ✓)?', 'In Oggi, quanto è comodo registrare le serie (chili, ripetizioni, ✓)?'],
    ['Quanto è facile modificarla (giorni, esercizi, serie)?', 'In Scheda, quanto è facile creare e modificare la scheda?'],
    ['Il calendario (allenato, saltato, previsto, riposo) è chiaro?', 'In Progressi, calendario e grafici sono chiari?'],
    ['Quanto ti è utile la sezione Mobilità?', 'In Mobilità, quanto ti sono utili gli esercizi di prima e dopo l’allenamento?'],
    ['Cosa ti piace di più?', null],
    ['Cosa manca o cosa cambieresti?', null]
  ];
  var pag2 = [
    ['Hai trovato errori o qualcosa che non funziona?', null],
    ['Se sì, raccontaci cosa è successo', null],
    ['Vuoi essere ricontattato? Lascia la tua email', null]
  ];

  // prima controlla che ci siano tutte: se ne manca una non tocca niente
  var tutte = pag0.concat(pag1, pag2), tenere = [], manca = [];
  tutte.forEach(function (x) { var it = trova(x[0]); if (it) tenere.push(it); else manca.push(x[0]); });
  if (manca.length) { Logger.log('Non trovate, nessuna modifica: ' + manca.join(' | ')); return; }
  var ids = tenere.map(function (i) { return i.getId(); });

  // via pagine, intestazioni e domande non più usate (dall'ultima, così gli indici restano validi)
  f.getItems().slice().reverse().forEach(function (i) {
    if (ids.indexOf(i.getId()) < 0) f.deleteItem(i);
  });

  // titoli nuovi
  tutte.forEach(function (x, n) {
    if (x[1]) tenere[n].setTitle(x[1]);
  });
  var prog = trova('In Progressi, calendario e grafici sono chiari?');
  if (prog) prog.asScaleItem().setLabels('Per niente', 'Chiarissimi');
  var err = trova('Se sì, raccontaci cosa è successo');
  if (err) err.setHelpText('Cosa stavi facendo, cosa è successo e cosa ti aspettavi.');

  // ordine finale e pagine
  var pos = 0;
  function metti(item) { f.moveItem(item.getIndex(), pos); pos++; }
  tenere.slice(0, pag0.length).forEach(metti);
  metti(f.addPageBreakItem().setTitle('Le sezioni'));
  tenere.slice(pag0.length, pag0.length + pag1.length).forEach(metti);
  metti(f.addPageBreakItem().setTitle('Problemi'));
  tenere.slice(pag0.length + pag1.length).forEach(metti);

  f.setDescription(
    'Grazie per provare FitSup! Bastano 2 minuti. ' +
    'Le risposte servono solo a migliorare l\'app e non sono collegate al tuo account. ' +
    'Le domande con * sono obbligatorie.'
  );

  Logger.log('PAGINE: ' + f.getItems().map(function (i) {
    return (i.getType() == T.PAGE_BREAK ? '## ' : '- ') + i.getTitle();
  }).join(' | '));
}
