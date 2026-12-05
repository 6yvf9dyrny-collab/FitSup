/**
 * FitSup · email automatica a ogni nuova risposta dei moduli «Il tuo parere» e «Segnalazioni»
 * (cioè ogni volta che il loro foglio delle risposte riceve una riga nuova).
 * L'email arriva all'account Google che ha attivato gli avvisi: l'indirizzo non è scritto nel codice.
 * Si esegue una volta sola «attivaAvvisiEmail» (rieseguirla non crea doppioni).
 * Per spegnere gli avvisi: «disattivaAvvisiEmail».
 */
var MODULI_AVVISO = [
  '1uhy4Hh1BZ8plljAybEDsSdA1mjfYH3cjVmzlkE_Etys', // FitSup · Il tuo parere
  '1I1gleeFRY2MzJdoCY4J9Nla7H0kw3GtziP44isudgXM'  // FitSup · Segnalazioni
];

function attivaAvvisiEmail() {
  disattivaAvvisiEmail();
  MODULI_AVVISO.forEach(function (id) {
    ScriptApp.newTrigger('avvisoNuovaRisposta').forForm(id).onFormSubmit().create();
  });
  Logger.log('AVVISI ATTIVI: ' + MODULI_AVVISO.length + ' moduli');
}

function disattivaAvvisiEmail() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() == 'avvisoNuovaRisposta') ScriptApp.deleteTrigger(t);
  });
}

function avvisoNuovaRisposta(e) {
  var f = e.source, r = e.response, titolo = f.getTitle();
  var righe = r.getItemResponses().map(function (ir) {
    var v = ir.getResponse();
    if (Array.isArray(v)) v = v.join(', ');
    return [ir.getItem().getTitle(), String(v == null ? '' : v)];
  }).filter(function (x) { return x[1].trim(); });
  var tipo = '', nome = '';
  righe.forEach(function (x) { if (x[0] == 'Tipo') tipo = x[1]; if (/^Nome/.test(x[0])) nome = x[1]; });

  var oggetto = titolo.indexOf('Segnalazioni') >= 0
    ? (tipo == 'Bug' ? '🐞 Nuovo bug' : '💡 Nuova idea') + ' da FitSup'
    : '📝 Nuovo parere su FitSup';
  if (nome) oggetto += ' · ' + nome;

  var foglio = f.getDestinationId()
    ? 'https://docs.google.com/spreadsheets/d/' + f.getDestinationId() + '/edit'
    : f.getEditUrl();
  var quando = Utilities.formatDate(r.getTimestamp(), 'Europe/Rome', 'dd/MM/yyyy HH:mm');
  var td = 'padding:6px 10px;border-bottom:1px solid #eee;vertical-align:top;';
  var html = '<div style="font-family:Arial,sans-serif;font-size:14px">'
    + '<h2 style="margin:0 0 4px">' + escAvviso_(titolo) + '</h2>'
    + '<p style="margin:0 0 12px;color:#666">' + quando + '</p>'
    + '<table style="border-collapse:collapse">' + righe.map(function (x) {
        return '<tr><td style="' + td + 'color:#555">' + escAvviso_(x[0]) + '</td>'
          + '<td style="' + td + '"><b>' + escAvviso_(x[1]).replace(/\n/g, '<br>') + '</b></td></tr>';
      }).join('') + '</table>'
    + '<p style="margin-top:16px"><a href="' + foglio + '">Apri il foglio delle risposte</a></p></div>';
  var testo = titolo + ' · ' + quando + '\n\n'
    + righe.map(function (x) { return x[0] + ': ' + x[1]; }).join('\n')
    + '\n\nFoglio delle risposte: ' + foglio;

  MailApp.sendEmail({
    to: Session.getEffectiveUser().getEmail(),
    subject: oggetto,
    body: testo,
    htmlBody: html,
    name: 'FitSup'
  });
}

function escAvviso_(s) {
  return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
}

/** Prova: manda un'email finta come se fosse arrivata una segnalazione (non scrive nulla nel foglio). */
function provaAvvisoEmail() {
  function voce(t, v) { return { getItem: function () { return { getTitle: function () { return t; } }; }, getResponse: function () { return v; } }; }
  avvisoNuovaRisposta({
    source: FormApp.openById(MODULI_AVVISO[1]),
    response: {
      getTimestamp: function () { return new Date(); },
      getItemResponses: function () { return [voce('Tipo', 'Idea'), voce('Descrizione', 'Questa è un\'email di PROVA degli avvisi FitSup: se la leggi, funziona.')]; }
    }
  });
  Logger.log('PROVA INVIATA');
}
