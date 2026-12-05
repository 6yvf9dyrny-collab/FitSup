/**
 * FitSup · crea il Google Modulo «Segnalazioni» (bug e idee inviati dall'app, Opzioni → Segnala un bug o un'idea)
 * e il foglio Google delle risposte nel tuo Drive. Data e ora le aggiunge Google da solo.
 * Si esegue una volta sola: nel Log di esecuzione trovi i link e il link precompilato con i codici entry.N
 * da copiare in public/index.html (SEGN_URL / SEGN_E).
 */
function creaModuloSegnalazioni() {
  var f = FormApp.create('FitSup · Segnalazioni');
  f.setDescription('Bug e idee inviati dall\'app FitSup (Opzioni → Segnala un bug o un\'idea).');
  f.setCollectEmail(false);
  f.setAllowResponseEdits(false);
  f.setConfirmationMessage('Grazie per la segnalazione!');
  var tipo = f.addMultipleChoiceItem().setTitle('Tipo').setChoiceValues(['Bug', 'Idea']).setRequired(true);
  var desc = f.addParagraphTextItem().setTitle('Descrizione').setRequired(true);
  var disp = f.addTextItem().setTitle('Dispositivo e versione');
  var nome = f.addTextItem().setTitle('Nome (facoltativo)');
  var ss = SpreadsheetApp.create('FitSup · Segnalazioni (risposte)');
  f.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  var pre = f.createResponse()
    .withItemResponse(tipo.createResponse('Bug'))
    .withItemResponse(desc.createResponse('DESC'))
    .withItemResponse(disp.createResponse('DISP'))
    .withItemResponse(nome.createResponse('NOME'))
    .toPrefilledUrl();
  Logger.log('MODULO: ' + f.getPublishedUrl());
  Logger.log('MODIFICA: ' + f.getEditUrl());
  Logger.log('FOGLIO: ' + ss.getUrl());
  Logger.log('PRECOMPILATO: ' + pre);
}
