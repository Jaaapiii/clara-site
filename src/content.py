M = '<a href="mailto:clara@jaaapiii.com">clara@jaaapiii.com</a>'
B = '<p><a class="key" href="mailto:clara@jaaapiii.com">clara@jaaapiii.com</a></p>'
def p(*t): return "".join(f"<p>{x}</p>" for x in t)
def h(t): return f"<h2>{t}</h2>"
def ul(*t): return "<ul>" + "".join(f"<li>{x}</li>" for x in t) + "</ul>"
def ol(*t): return "<ol>" + "".join(f"<li>{x}</li>" for x in t) + "</ol>"

L = {
"it": dict(name="Italiano", skip="Vai al contenuto", pages="Pagine", langs="Lingue",
 nav=("Privacy", "Assistenza", "Accessibilità"),
 privacy=("Informativa sulla privacy di Clara",
  p("Clara non raccoglie dati.",
    "Quello che scrivi con la tastiera non viene salvato né inviato a nessuno. Le impostazioni restano sul tuo dispositivo.")
  + h("Se mi scrivi un’email") + p(f"Se scrivi a {M}, uso il tuo indirizzo e i dati sul dispositivo solo per risponderti e capire il problema. Quando la conversazione è conclusa, cancello le email.")
  + h("Questo sito") + p("Non usa cookie né tracciamenti. È ospitato da GitHub, che registra l’indirizzo IP di chi lo visita per motivi di sicurezza.")
  + p('Ultimo aggiornamento: <time datetime="2026-12-26">26 dicembre 2026</time>')),
 support=("Assistenza per Clara",
  h("Scrivimi") + p("Se un tasto ha il nome sbagliato, qualcosa è scomodo o manca la tua lingua, scrivimi:") + B
  + p("Se puoi, indica il modello del dispositivo e la versione di iOS o iPadOS. Il pulsante «Scrivimi un’email» nell’app li aggiunge da solo.")
  + h("Attivare Clara") + ol("Apri l’app Clara e seleziona «Apri Impostazioni».", "Seleziona Tastiere e attiva «Italiano».")
  + h("Passare a Clara mentre scrivi") + p("Tieni premuto il tasto Cambia tastiera, quello con il globo, e scegli «Italiano — Clara».")
  + h("Compare la tastiera di Apple") + p("Nei campi delle password e in alcuni campi per i numeri di telefono è normale: lo decide iOS.", "In un altro campo, esci e rientra. Se non basta, scegli di nuovo Clara con il tasto Cambia tastiera.")
  + h("Cambiare colori e dimensioni") + p("Nella tastiera seleziona Impostazioni, il tasto con l’ingranaggio. Ogni lingua ha le sue impostazioni.")
  + h("Dettare") + p("Clara non ha la dettatura. Usa il tasto Avvia dettatura, quello con il microfono, se il tuo iPhone lo mostra sotto la tastiera. Altrimenti passa alla tastiera di Apple.")),
 accessibility=("Accessibilità di Clara",
  p("Clara è una tastiera per iPhone e iPad pensata a partire dalle persone con ipovisione.")
  + h("Cosa funziona") + ul("Lettere e simboli hanno un contrasto di almeno 7:1 con il tasto, in tutti i temi.", "Puoi scegliere colori, altezza dei tasti, dimensione delle lettere e grassetto.", "Gli accenti hanno i loro tasti: non serve tenere premuta una lettera.", "Su iPhone ho provato la tastiera italiana con VoiceOver: scrivere, cancellare, spostare il cursore, usare maiuscole, simboli e accenti, cambiare le impostazioni e passare a un’altra tastiera.", "Su iPad ho controllato VoiceOver solo sul simulatore.")
  + h("Cosa non ho ancora provato") + ul("VoiceOver su iPhone con le tastiere nelle altre lingue.", "Controllo vocale.")
  + h("I limiti") + ul("Nei campi delle password e in alcuni campi per i numeri di telefono compare la tastiera di Apple.", "Clara non ha suggerimenti, correzione automatica né dettatura.", "Su iPhone in orizzontale i tasti sono più bassi.")
  + h("Segnala un problema") + p("Se qualcosa ti impedisce di usare Clara, scrivimi:") + B)),

"en": dict(name="English", skip="Skip to content", pages="Pages", langs="Languages",
 nav=("Privacy", "Support", "Accessibility"),
 privacy=("Clara privacy policy",
  p("Clara does not collect any data.",
    "What you type with the keyboard is not saved or sent to anyone. Your settings stay on your device.")
  + h("If you email me") + p(f"If you write to {M}, I use your address and the device details only to reply and to understand the problem. When the conversation is over, I delete the emails.")
  + h("This website") + p("It uses no cookies and no tracking. It is hosted by GitHub, which logs visitors’ IP addresses for security purposes.")
  + p('Last updated: <time datetime="2026-12-26">December 26, 2026</time>')),
 support=("Clara support",
  h("Write to me") + p("If a key has the wrong name, something is awkward to use or your language is missing, write to me:") + B
  + p("If you can, include your device model and your iOS or iPadOS version. The “Email me” button in the app adds them for you.")
  + h("Turn on Clara") + ol("Open the Clara app and select “Open Settings”.", "Select Keyboards and turn on “English”.")
  + h("Switch to Clara while typing") + p("Hold down the Next keyboard key, the one with the globe, and choose “English — Clara”.")
  + h("The Apple keyboard appears") + p("In password fields and some phone number fields this is normal: iOS decides it.", "In any other field, leave the field and go back to it. If that’s not enough, choose Clara again with the Next keyboard key.")
  + h("Change colors and sizes") + p("On the keyboard, select Settings, the key with the gear. Each language has its own settings.")
  + h("Dictate") + p("Clara has no dictation. Use the Dictate key, the one with the microphone, if your iPhone shows it below the keyboard. Otherwise, switch to the Apple keyboard.")),
 accessibility=("Clara accessibility",
  p("Clara is a keyboard for iPhone and iPad, designed starting from people with low vision.")
  + h("What works") + ul("Letters and symbols have a contrast of at least 7:1 with their key, in every theme.", "You can choose colors, key height, letter size and bold letters.", "Accented letters have their own keys: you don’t need to hold down a letter.", "On iPhone, I have tested the Italian keyboard with VoiceOver: typing, deleting, moving the cursor, using capital letters, symbols and accented letters, changing the settings and switching to another keyboard.", "On iPad, I have checked VoiceOver only in the simulator.")
  + h("What I haven’t tested yet") + ul("VoiceOver on iPhone with the keyboards in the other languages.", "Voice Control.")
  + h("Limits") + ul("In password fields and some phone number fields, the Apple keyboard appears.", "Clara has no suggestions, autocorrection or dictation.", "On iPhone in landscape, the keys are shorter.")
  + h("Report a problem") + p("If something stops you from using Clara, write to me:") + B)),

"fr": dict(name="Français", skip="Aller au contenu", pages="Pages", langs="Langues",
 nav=("Confidentialité", "Assistance", "Accessibilité"),
 privacy=("Politique de confidentialité de Clara",
  p("Clara ne collecte aucune donnée.",
    "Ce que vous écrivez avec le clavier n’est ni enregistré ni envoyé à qui que ce soit. Les réglages restent sur votre appareil.")
  + h("Si vous m’écrivez un e-mail") + p(f"Si vous écrivez à {M}, j’utilise votre adresse et les informations sur l’appareil uniquement pour vous répondre et comprendre le problème. Une fois la conversation terminée, je supprime les e-mails.")
  + h("Ce site") + p("Il n’utilise ni cookies ni traceurs. Il est hébergé par GitHub, qui enregistre l’adresse IP des visiteurs pour des raisons de sécurité.")
  + p('Dernière mise à jour : <time datetime="2026-12-26">26 décembre 2026</time>')),
 support=("Assistance pour Clara",
  h("Écrivez-moi") + p("Si une touche porte un nom incorrect, si quelque chose est peu pratique ou si votre langue manque, écrivez-moi :") + B
  + p("Si possible, indiquez le modèle de l’appareil et la version d’iOS ou d’iPadOS. Le bouton « Écrivez-moi un e-mail » de l’app les ajoute automatiquement.")
  + h("Activer Clara") + ol("Ouvrez l’app Clara et sélectionnez « Ouvrir Réglages ».", "Sélectionnez Claviers et activez « Français ».")
  + h("Passer à Clara pendant que vous écrivez") + p("Maintenez appuyée la touche Changer de clavier, celle avec le globe, et choisissez « Français — Clara ».")
  + h("Le clavier d’Apple apparaît") + p("Dans les champs de mot de passe et certains champs de numéro de téléphone, c’est normal : c’est iOS qui le décide.", "Dans un autre champ, quittez le champ puis revenez-y. Si cela ne suffit pas, choisissez de nouveau Clara avec la touche Changer de clavier.")
  + h("Changer les couleurs et les tailles") + p("Sur le clavier, sélectionnez Réglages, la touche avec l’engrenage. Chaque langue a ses propres réglages.")
  + h("Dicter") + p("Clara ne propose pas la dictée. Utilisez la touche Dicter, celle avec le micro, si votre iPhone l’affiche sous le clavier. Sinon, passez au clavier d’Apple.")),
 accessibility=("Accessibilité de Clara",
  p("Clara est un clavier pour iPhone et iPad, conçu en partant des personnes malvoyantes.")
  + h("Ce qui fonctionne") + ul("Les lettres et les symboles ont un contraste d’au moins 7:1 avec la touche, dans tous les thèmes.", "Vous pouvez choisir les couleurs, la hauteur des touches, la taille des lettres et le gras.", "Les lettres accentuées ont leurs propres touches : pas besoin de maintenir une lettre appuyée.", "Sur iPhone, j’ai testé le clavier italien avec VoiceOver : écrire, effacer, déplacer le curseur, utiliser les majuscules, les symboles et les lettres accentuées, modifier les réglages et passer à un autre clavier.", "Sur iPad, j’ai vérifié VoiceOver uniquement dans le simulateur.")
  + h("Ce que je n’ai pas encore testé") + ul("VoiceOver sur iPhone avec les claviers dans les autres langues.", "Contrôle vocal.")
  + h("Les limites") + ul("Dans les champs de mot de passe et certains champs de numéro de téléphone, le clavier d’Apple apparaît.", "Clara n’a ni suggestions, ni correction automatique, ni dictée.", "Sur iPhone en mode paysage, les touches sont moins hautes.")
  + h("Signaler un problème") + p("Si quelque chose vous empêche d’utiliser Clara, écrivez-moi :") + B)),

"de": dict(name="Deutsch", skip="Zum Inhalt", pages="Seiten", langs="Sprachen",
 nav=("Datenschutz", "Hilfe", "Barrierefreiheit"),
 privacy=("Datenschutzerklärung für Clara",
  p("Clara sammelt keine Daten.",
    "Was du mit der Tastatur schreibst, wird weder gespeichert noch an jemanden gesendet. Die Einstellungen bleiben auf deinem Gerät.")
  + h("Wenn du mir eine E-Mail schreibst") + p(f"Wenn du an {M} schreibst, verwende ich deine Adresse und die Angaben zum Gerät nur, um dir zu antworten und das Problem zu verstehen. Wenn die Unterhaltung abgeschlossen ist, lösche ich die E-Mails.")
  + h("Diese Website") + p("Sie verwendet keine Cookies und kein Tracking. Sie wird von GitHub gehostet. GitHub speichert aus Sicherheitsgründen die IP-Adressen der Besuche.")
  + p('Zuletzt aktualisiert: <time datetime="2026-12-26">26. Dezember 2026</time>')),
 support=("Hilfe zu Clara",
  h("Schreib mir") + p("Wenn eine Taste falsch benannt ist, etwas umständlich ist oder deine Sprache fehlt, schreib mir:") + B
  + p("Gib wenn möglich das Gerätemodell und die Version von iOS oder iPadOS an. Die Taste „Schreib mir eine E-Mail“ in der App fügt beides automatisch hinzu.")
  + h("Clara aktivieren") + ol("Öffne die App Clara und wähle „Einstellungen öffnen“.", "Wähle Tastaturen und aktiviere „Deutsch“.")
  + h("Beim Schreiben zu Clara wechseln") + p("Halte die Taste Tastatur wechseln, die mit der Weltkugel, gedrückt und wähle „Deutsch — Clara“.")
  + h("Die Apple-Tastatur erscheint") + p("In Passwortfeldern und manchen Feldern für Telefonnummern ist das normal: Das legt iOS fest.", "In einem anderen Feld: Verlasse das Feld und kehre dorthin zurück. Wenn das nicht reicht, wähle Clara erneut mit der Taste Tastatur wechseln.")
  + h("Farben und Größen ändern") + p("Wähle auf der Tastatur Einstellungen, die Taste mit dem Zahnrad. Jede Sprache hat eigene Einstellungen.")
  + h("Diktieren") + p("Clara hat keine Diktierfunktion. Verwende die Taste Diktieren, die mit dem Mikrofon, wenn dein iPhone sie unter der Tastatur anzeigt. Wechsle sonst zur Apple-Tastatur.")),
 accessibility=("Barrierefreiheit von Clara",
  p("Clara ist eine Tastatur für iPhone und iPad. Ausgangspunkt der Gestaltung sind Menschen mit Sehbehinderung.")
  + h("Was funktioniert") + ul("Buchstaben und Symbole haben in allen Farbschemata einen Kontrast von mindestens 7:1 zur Taste.", "Du kannst Farben, Tastenhöhe, Buchstabengröße und Fettschrift wählen.", "Umlaute, ß und Buchstaben mit Akzent haben eigene Tasten: Du musst keinen Buchstaben gedrückt halten.", "Auf dem iPhone habe ich die italienische Tastatur mit VoiceOver getestet: schreiben, löschen, den Cursor bewegen, Großbuchstaben, Symbole und Buchstaben mit Akzent verwenden, die Einstellungen ändern und zu einer anderen Tastatur wechseln.", "Auf dem iPad habe ich VoiceOver nur im Simulator geprüft.")
  + h("Was ich noch nicht getestet habe") + ul("VoiceOver auf dem iPhone mit den Tastaturen in den anderen Sprachen.", "Sprachsteuerung.")
  + h("Einschränkungen") + ul("In Passwortfeldern und manchen Feldern für Telefonnummern erscheint die Apple-Tastatur.", "Clara hat keine Vorschläge, keine Autokorrektur und keine Diktierfunktion.", "Auf dem iPhone im Querformat sind die Tasten niedriger.")
  + h("Ein Problem melden") + p("Wenn dich etwas daran hindert, Clara zu benutzen, schreib mir:") + B)),

"es": dict(name="Español", skip="Ir al contenido", pages="Páginas", langs="Idiomas",
 nav=("Privacidad", "Ayuda", "Accesibilidad"),
 privacy=("Política de privacidad de Clara",
  p("Clara no recopila datos.",
    "Lo que escribes con el teclado no se guarda ni se envía a nadie. Los ajustes se quedan en tu dispositivo.")
  + h("Si me escribes un correo") + p(f"Si escribes a {M}, uso tu dirección y los datos del dispositivo solo para responderte y entender el problema. Cuando la conversación termina, borro los correos.")
  + h("Este sitio web") + p("No usa cookies ni rastreo. Está alojado en GitHub, que registra la dirección IP de quienes lo visitan por motivos de seguridad.")
  + p('Última actualización: <time datetime="2026-12-26">26 de diciembre de 2026</time>')),
 support=("Ayuda de Clara",
  h("Escríbeme") + p("Si una tecla tiene un nombre incorrecto, algo resulta incómodo o falta tu idioma, escríbeme:") + B
  + p("Si puedes, indica el modelo del dispositivo y la versión de iOS o iPadOS. El botón «Escríbeme un correo» de la app los añade automáticamente.")
  + h("Activar Clara") + ol("Abre la app Clara y selecciona «Abrir Ajustes».", "Selecciona Teclados y activa «Español».")
  + h("Cambiar a Clara mientras escribes") + p("Mantén pulsada la tecla Cambiar teclado, la del globo, y elige «Español — Clara».")
  + h("Aparece el teclado de Apple") + p("En los campos de contraseña y en algunos campos de número de teléfono es normal: lo decide iOS.", "En otro campo, sal y vuelve a entrar. Si no basta, elige Clara de nuevo con la tecla Cambiar teclado.")
  + h("Cambiar colores y tamaños") + p("En el teclado, selecciona Ajustes, la tecla del engranaje. Cada idioma tiene sus propios ajustes.")
  + h("Dictar") + p("Clara no tiene dictado. Usa la tecla Dictar, la del micrófono, si tu iPhone la muestra debajo del teclado. Si no, cambia al teclado de Apple.")),
 accessibility=("Accesibilidad de Clara",
  p("Clara es un teclado para iPhone y iPad pensado a partir de las personas con baja visión.")
  + h("Qué funciona") + ul("Las letras y los símbolos tienen un contraste de al menos 7:1 con la tecla, en todos los temas.", "Puedes elegir los colores, la altura de las teclas, el tamaño de las letras y la negrita.", "Las letras acentuadas tienen sus propias teclas: no hace falta mantener pulsada una letra.", "En el iPhone he probado el teclado italiano con VoiceOver: escribir, borrar, mover el cursor, usar mayúsculas, símbolos y letras acentuadas, cambiar los ajustes y pasar a otro teclado.", "En el iPad he comprobado VoiceOver solo en el simulador.")
  + h("Qué no he probado todavía") + ul("VoiceOver en el iPhone con los teclados en los otros idiomas.", "Control por voz.")
  + h("Los límites") + ul("En los campos de contraseña y en algunos campos de número de teléfono aparece el teclado de Apple.", "Clara no tiene sugerencias, corrección automática ni dictado.", "En el iPhone en horizontal, las teclas son más bajas.")
  + h("Informar de un problema") + p("Si algo te impide usar Clara, escríbeme:") + B)),
}
