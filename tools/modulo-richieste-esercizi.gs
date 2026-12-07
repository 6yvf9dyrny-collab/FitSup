/**
 * FitSup · crea il Google Modulo «Richieste esercizi» (Scheda → Database esercizi → «Chiedi di aggiungerlo»,
 * e Opzioni → Esercizio mancante) e il foglio Google delle risposte, tutti e due nella cartella «FitSup» del Drive
 * (se la cartella non c'è, la crea). Data e ora le aggiunge Google da solo.
 * Si esegue una volta sola: nel Log di esecuzione trovi la riga REQ da copiare in public/index.html (REQ_URL / REQ_E).
 */
function creaModuloRichiesteEsercizi() {
  var it = DriveApp.getFoldersByName('FitSup');
  var dir = it.hasNext() ? it.next() : DriveApp.createFolder('FitSup');

  var f = FormApp.create('FitSup · Richieste esercizi');
  f.setDescription('Esercizi che mancano nel database, chiesti dall\'app FitSup.');
  f.setCollectEmail(false);
  f.setAllowResponseEdits(false);
  f.setConfirmationMessage('Grazie! Valutiamo l\'esercizio e lo aggiungiamo al database.');
  var nome = f.addTextItem().setTitle('Esercizio').setRequired(true);
  var mu = f.addTextItem().setTitle('Muscolo principale');
  var desc = f.addParagraphTextItem().setTitle('Come si esegue');
  var disp = f.addTextItem().setTitle('Dispositivo e versione');

  var ss = SpreadsheetApp.create('FitSup · Richieste esercizi (risposte)');
  f.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  // tutti e due nella cartella FitSup
  DriveApp.getFileById(f.getId()).moveTo(dir);
  DriveApp.getFileById(ss.getId()).moveTo(dir);

  var pre = f.createResponse()
    .withItemResponse(nome.createResponse('NOME'))
    .withItemResponse(mu.createResponse('MUSC'))
    .withItemResponse(desc.createResponse('DESC'))
    .withItemResponse(disp.createResponse('DISP'))
    .toPrefilledUrl();
  function e(v) { var m = pre.match(new RegExp('entry\\.(\\d+)=' + v)); return m ? m[1] : '?'; }
  var url = f.getPublishedUrl().replace(/\/viewform.*$/, '/formResponse');

  Logger.log('CARTELLA: ' + dir.getUrl());
  Logger.log('MODULO: ' + f.getPublishedUrl());
  Logger.log('FOGLIO: ' + ss.getUrl());
  Logger.log("REQ: var REQ_URL='" + url + "',REQ_E={nome:'" + e('NOME') + "',mu:'" + e('MUSC') + "',desc:'" + e('DESC') + "',disp:'" + e('DISP') + "'};");
}
