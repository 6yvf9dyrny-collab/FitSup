/**
 * FitSup · aggiorna il modulo di feedback esistente: una pagina per ogni sezione dell'app
 * (Oggi, Scheda, Progressi, Mobilità, Opzioni) al posto della griglia «Quanto ti è utile…».
 * Le domande su colore e tema vengono spostate (non ricreate) nella pagina Opzioni, così le risposte
 * già arrivate restano nella stessa colonna del foglio. Si esegue una volta sola: se la pagina «Oggi»
 * c'è già, non fa nulla. Testo delle domande: tools/modulo-feedback-domande.txt
 */
function aggiornaModuloSezioni() {
  var f = FormApp.openById('1uhy4Hh1BZ8plljAybEDsSdA1mjfYH3cjVmzlkE_Etys');
  function trova(t) { return f.getItems().filter(function (i) { return i.getTitle() === t; })[0] || null; }
  if (trova('Oggi')) { Logger.log('Già aggiornato: nessuna modifica.'); return; }

  f.setDescription(
    'Grazie per provare FitSup! Bastano circa 5 minuti. ' +
    'Le risposte servono solo a migliorare l\'app e non sono collegate al tuo account. ' +
    'Le domande con * sono obbligatorie.'
  );

  // via la griglia e la pagina «Le funzioni»
  var griglia = trova('Quanto ti è utile…'); if (griglia) f.deleteItem(griglia);
  var pagFunz = trova('Le funzioni'); if (pagFunz) f.deleteItem(pagFunz);

  var colore = trova('Quale colore dell\'app preferisci?');
  var tema = trova('E il tema?');
  var pos = trova('Problemi').getIndex();   // le pagine nuove vanno subito prima di «Problemi»

  function metti(item) { f.moveItem(item.getIndex(), pos); pos++; return item; }
  function pagina(t) { return metti(f.addPageBreakItem().setTitle(t)); }
  function scala(t, a, b) { return metti(f.addScaleItem().setTitle(t).setBounds(1, 5).setLabels(a, b)); }
  function scelta(t, v) { return metti(f.addMultipleChoiceItem().setTitle(t).setChoiceValues(v)); }
  function testo(t) { return metti(f.addParagraphTextItem().setTitle(t)); }
  function sposta(item) { if (!item) return; var i = item.getIndex(); if (i < pos) pos--; f.moveItem(i, pos); pos++; }

  pagina('Oggi');
  scala('Quanto è comodo registrare le serie (chili, ripetizioni, ✓)?', 'Scomodo', 'Comodissimo');
  scelta('Il timer di recupero ti è utile?', ['Molto', 'Abbastanza', 'Poco', 'Non l\'ho usato']);
  scelta('Il riepilogo che compare dopo aver salvato l\'allenamento ti è utile?', ['Molto', 'Abbastanza', 'Poco', 'Non l\'ho visto']);
  testo('Cosa cambieresti in Oggi?');

  pagina('Scheda');
  scelta('Come hai creato la tua scheda?', ['Da un modello pronto', 'Da zero', 'Importata da un file o da un testo', 'Non l\'ho ancora creata']);
  scala('Quanto è facile modificarla (giorni, esercizi, serie)?', 'Difficile', 'Facilissimo');
  scelta('La mappa dei muscoli ti è utile?', ['Molto', 'Abbastanza', 'Poco', 'Non l\'ho usata']);
  testo('Cosa cambieresti in Scheda?');

  pagina('Progressi');
  scala('Il calendario (allenato, saltato, previsto, riposo) è chiaro?', 'Per niente', 'Chiarissimo');
  scelta('I grafici e i miglioramenti degli esercizi ti sono utili?', ['Molto', 'Abbastanza', 'Poco', 'Non li ho visti']);
  testo('Cosa cambieresti in Progressi?');

  pagina('Mobilità');
  scelta('Fai la routine di mobilità prima di allenarti?', ['Sempre', 'A volte', 'Mai']);
  scala('Quanto ti è utile la sezione Mobilità?', 'Per niente', 'Moltissimo');
  testo('Cosa cambieresti in Mobilità?');

  pagina('Opzioni');
  sposta(colore);
  sposta(tema);
  scelta('Hai attivato i promemoria degli allenamenti?', ['Sì, e arrivano', 'Sì, ma non arrivano', 'No']);
  scelta('Hai aggiunto FitSup alla schermata Home del telefono?', ['Sì', 'No', 'Non sapevo si potesse']);
  testo('Cosa cambieresti in Opzioni?');

  Logger.log('PAGINE: ' + f.getItems().map(function (i) {
    return (i.getType() == FormApp.ItemType.PAGE_BREAK || i.getType() == FormApp.ItemType.SECTION_HEADER ? '## ' : '- ') + i.getTitle();
  }).join(' | '));
}
