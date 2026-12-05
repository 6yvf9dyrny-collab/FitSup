/**
 * FitSup · crea il Google Modulo di feedback per chi sta provando l'app.
 *
 * Come si usa (una volta sola):
 *   1. Apri https://script.google.com e premi «Nuovo progetto».
 *   2. Cancella il codice che c'è e incolla tutto questo file.
 *   3. In alto scegli la funzione «creaModuloFeedback» e premi «Esegui».
 *   4. Google chiede l'autorizzazione a creare moduli nel tuo Drive: accetta.
 *   5. In basso, nel «Log di esecuzione», trovi due link:
 *      - «Da mandare agli utenti»: il link del modulo da compilare;
 *      - «Per modificarlo»: il modulo nel tuo Drive, dove vedi anche le risposte.
 * Ogni esecuzione crea un modulo nuovo: eseguilo una volta sola.
 */
function creaModuloFeedback() {
  var f = FormApp.create('FitSup · Il tuo parere');
  f.setDescription(
    'Grazie per provare FitSup! Bastano 3–4 minuti. ' +
    'Le risposte servono solo a migliorare l\'app e non sono collegate al tuo account. ' +
    'Le domande con * sono obbligatorie.'
  );
  f.setCollectEmail(false);
  f.setLimitOneResponsePerUser(false);
  f.setAllowResponseEdits(false);
  f.setProgressBar(true);
  f.setConfirmationMessage('Grazie! Il tuo parere ci aiuta a migliorare FitSup. 💪');

  // ---------- 1. Chi sei ----------
  f.addSectionHeaderItem().setTitle('Chi sei');

  f.addTextItem()
    .setTitle('Nome e cognome (facoltativo)')
    .setHelpText('Non è obbligatorio: puoi lasciarlo vuoto e rispondere in forma anonima.')
    .setRequired(false);

  f.addMultipleChoiceItem()
    .setTitle('Su cosa usi FitSup?')
    .setChoiceValues(['App Android', 'App iPhone', 'Sito sul telefono', 'Sito sul computer'])
    .showOtherOption(true)
    .setRequired(true);

  f.addMultipleChoiceItem()
    .setTitle('Da quanto tempo la usi?')
    .setChoiceValues(['Meno di una settimana', '1–4 settimane', 'Più di un mese'])
    .setRequired(true);

  f.addMultipleChoiceItem()
    .setTitle('Quante volte ti alleni a settimana?')
    .setChoiceValues(['1–2', '3–4', '5 o più'])
    .setRequired(false);

  // ---------- 2. Impressione generale ----------
  f.addPageBreakItem().setTitle('Impressione generale');

  f.addScaleItem()
    .setTitle('Nel complesso, quanto ti piace FitSup?')
    .setBounds(1, 5).setLabels('Per niente', 'Moltissimo')
    .setRequired(true);

  f.addScaleItem()
    .setTitle('Quanto è facile da usare?')
    .setBounds(1, 5).setLabels('Difficile', 'Facilissima')
    .setRequired(true);

  f.addScaleItem()
    .setTitle('Quanto si legge bene sul telefono (testi, tasti, colori)?')
    .setBounds(1, 5).setLabels('Male', 'Benissimo')
    .setRequired(true);

  f.addMultipleChoiceItem()
    .setTitle('Il tutorial iniziale ti è stato utile?')
    .setChoiceValues(['Sì', 'In parte', 'No', 'Non l\'ho visto / l\'ho saltato'])
    .setRequired(false);

  // ---------- 3. Le funzioni ----------
  f.addPageBreakItem().setTitle('Le funzioni')
    .setHelpText('Dicci quanto ti è utile ogni parte dell\'app. Se non l\'hai provata, scegli «Non l\'ho usata».');

  f.addGridItem()
    .setTitle('Quanto ti è utile…')
    .setRows([
      'Scheda (programma della settimana)',
      'Oggi: registrare le serie',
      'Timer di recupero',
      'Calendario e progressi',
      'Mappa dei muscoli',
      'Riepilogo dopo l\'allenamento',
      'Mobilità',
      'Promemoria degli allenamenti',
      'Temi a colori'
    ])
    .setColumns(['Molto utile', 'Utile', 'Poco utile', 'Non l\'ho usata'])
    .setRequired(false);

  f.addMultipleChoiceItem()
    .setTitle('Quale colore dell\'app preferisci?')
    .setChoiceValues(['Verde', 'Blu', 'Arancio', 'Viola', 'Grigio', 'Non li ho provati'])
    .setRequired(false);

  f.addMultipleChoiceItem()
    .setTitle('E il tema?')
    .setChoiceValues(['Scuro', 'Chiaro', 'Automatico'])
    .setRequired(false);

  // ---------- 4. Problemi ----------
  f.addPageBreakItem().setTitle('Problemi');

  f.addMultipleChoiceItem()
    .setTitle('Hai trovato errori o qualcosa che non funziona?')
    .setChoiceValues(['Sì', 'No'])
    .setRequired(true);

  f.addParagraphTextItem()
    .setTitle('Se sì, raccontaci cosa è successo')
    .setHelpText('Cosa stavi facendo, cosa è successo e cosa ti aspettavi. ' +
                 'Se hai uno screenshot, mandacelo pure in chat.');

  f.addTextItem()
    .setTitle('Che telefono usi?')
    .setHelpText('Per esempio «Samsung Galaxy S23» o «iPhone 15». Facoltativo.');

  // ---------- 5. Idee ----------
  f.addPageBreakItem().setTitle('Idee e suggerimenti');

  f.addParagraphTextItem().setTitle('Cosa ti piace di più?');
  f.addParagraphTextItem().setTitle('Cosa manca o cosa cambieresti?');

  f.addScaleItem()
    .setTitle('Quanto consiglieresti FitSup a un amico che si allena?')
    .setBounds(0, 10).setLabels('Per niente', 'Sicuramente')
    .setRequired(true);

  f.addTextItem()
    .setTitle('Vuoi essere ricontattato? Lascia la tua email')
    .setHelpText('Facoltativo: solo se ti va di aiutarci con altre prove.');

  Logger.log('Da mandare agli utenti: ' + f.getPublishedUrl());
  Logger.log('Per modificarlo e vedere le risposte: ' + f.getEditUrl());
}
