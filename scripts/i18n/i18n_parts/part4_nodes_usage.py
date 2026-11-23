# LANA-63 — catalog part 4: nodes.html, usage.html, admin-usage.html.
# Fachbegriffe (Node, Token, Modell, Credits, Wholesale, Whitelist, Tailscale,
# Owner, Provider, VRAM, Admin, Usage) stay untranslated in every locale.

KEYS = {
    # ============================================================ nodes.html
    # Der Titel laedt ein, statt eine Rolle zu verlangen: die Seite ist fuer jedes
    # Konto der Einstieg ("Teile deine GPU"), nicht die Visitenkarte der Provider.
    "node.page.eyebrow": {"en": "Your node", "de": "Deine Node", "es": "Tu node", "fr": "Votre node"},
    "gpu-bereitstellen": {"en": "Share your GPU", "de": "Teile deine GPU", "es": "Comparte tu GPU", "fr": "Partagez votre GPU"},
    "node-registrieren": {"en": "Register node", "de": "Node registrieren", "es": "Registrar node", "fr": "Enregistrer le node"},
    "node-registrieren-agent-starten-fertig-70": {
        "en": "One machine with a free GPU is enough: the agent signs in with your account key and takes jobs. 70 % of the job cost is credited to you as Credits.",
        "de": "Ein Rechner mit freier GPU genügt: der Agent meldet sich mit deinem Account-Schlüssel an und nimmt Aufträge an. 70 % der Job-Kosten gehen als Credits an dich.",
        "es": "Basta un equipo con una GPU libre: el agente se registra con la clave de tu cuenta y acepta trabajos. El 70 % del coste del trabajo se te abona en Credits.",
        "fr": "Une machine avec un GPU libre suffit : l'agent s'authentifie avec la clé de votre compte et prend des tâches. 70 % du coût de la tâche vous sont crédités en Credits.",
        },
    "alle-nodes-auswaehlen": {"en": "Select all nodes", "de": "Alle Nodes auswählen", "es": "Seleccionar todos los nodes", "fr": "Sélectionner tous les nodes"},
    "alle-auswaehlen": {"en": "Select all", "de": "Alle auswählen", "es": "Seleccionar todo", "fr": "Tout sélectionner"},
    "whitelist-setzen": {"en": "Set allow-list", "de": "Whitelist setzen", "es": "Definir lista blanca", "fr": "Définir la liste blanche"},
    "auswahl-aufheben": {"en": "Clear selection", "de": "Auswahl aufheben", "es": "Anular selección", "fr": "Désélectionner"},
    "ausgewaehlt": {"en": "selected", "de": "ausgewählt", "es": "seleccionados", "fr": "sélectionnés"},
    "status-toggeln": {"en": "Toggle status", "de": "Status toggeln", "es": "Alternar estado", "fr": "Basculer le statut"},
    "anfrage": {"en": "Request", "de": "Anfrage", "es": "Solicitud", "fr": "Demande"},
    "z-b-wohnzimmer-rtx-4090": {"en": "e.g. living room RTX 4090", "de": "z. B. Wohnzimmer RTX 4090", "es": "p. ej. salón RTX 4090", "fr": "p. ex. salon RTX 4090"},
    "rtx-4090": {"en": "RTX 4090", "de": "RTX 4090", "es": "RTX 4090", "fr": "RTX 4090"},
    "vram-gb": {"en": "VRAM (GB)", "de": "VRAM (GB)", "es": "VRAM (GB)", "fr": "VRAM (GB)"},
    "vram-angenommen-keine-gpu-erkannt": {
        "en": "VRAM assumed — no GPU detected: the pool will not route jobs here until NODE_VRAM_GB is set",
        "de": "VRAM angenommen — keine GPU erkannt: der Pool schickt dieser Node keinen Auftrag, bis NODE_VRAM_GB gesetzt ist",
        "es": "VRAM supuesta — no se detecta GPU: el pool no enviará trabajos a este node hasta que se defina NODE_VRAM_GB",
        "fr": "VRAM supposée — aucun GPU détecté : le pool n’enverra aucune tâche à ce node tant que NODE_VRAM_GB n’est pas défini",
    },
    "stundensatz-credits": {"en": "Rate (Credits)", "de": "Stundensatz (Credits)", "es": "Tarifa (Credits)", "fr": "Tarif (Credits)"},
    "adresse-leer-lassen-der-agent-meldet": {"en": "Leave empty: the agent reports its own address with the first heartbeat (the usual case on DHCP). Prefer a fixed address? Enter a name — DNS/mDNS such as mein-gpu.local:11435, not an IP.", "de": "Leer lassen: der Agent meldet seine Adresse beim ersten Heartbeat selbst (üblich in DHCP-Netzen). Feste Adresse? Dann einen Namen eintragen — DNS/mDNS wie mein-gpu.local:11435 statt einer IP.", "es": "Déjalo vacío: el agente comunica su dirección con el primer heartbeat (lo habitual en DHCP). ¿Prefieres una dirección fija? Usa un nombre — DNS/mDNS como mein-gpu.local:11435, no una IP.", "fr": "Laissez vide : l’agent annonce sa propre adresse au premier heartbeat (le cas habituel en DHCP). Adresse fixe ? Utilisez un nom — DNS/mDNS comme mein-gpu.local:11435, pas une IP."},
    "der-pool-routet-ausschliesslich-ueber-das": {"en": "The pool routes exclusively over the tailnet — publicly reachable nodes are not intended.", "de": "Der Pool routet ausschließlich über das Tailnet — public erreichbare Nodes sind nicht vorgesehen.", "es": "El pool enruta exclusivamente por el tailnet — no se contemplan nodes accesibles públicamente.", "fr": "Le pool route exclusivement via le tailnet — les nodes accessibles publiquement ne sont pas prévus."},
    "beschreibung-optional": {"en": "Description (optional)", "de": "Beschreibung (optional)", "es": "Descripción (opcional)", "fr": "Description (facultative)"},
    "node-einreichen": {"en": "Submit node", "de": "Node einreichen", "es": "Enviar node", "fr": "Soumettre le node"},
    "modelle-die-diese-node-teilen-darf": {"en": "Models this node may share", "de": "Modelle, die diese Node teilen darf", "es": "Modelos que este node puede compartir", "fr": "Modèles que ce node peut partager"},
    "leer-standard-alle-lokalen-modelle-keine": {"en": "Empty = default (all local models, no cloud). Choose explicitly to restrict.", "de": "Leer = Standard (alle lokalen Modelle, keine Cloud). Explizit auswählen, um einzuschränken.", "es": "Vacío = por defecto (todos los modelos locales, sin cloud). Elige explícitamente para restringir.", "fr": "Vide = par défaut (tous les modèles locaux, pas de cloud). Choisissez explicitement pour restreindre."},
    "modelle-werden-geladen": {"en": "Loading models…", "de": "Modelle werden geladen…", "es": "Cargando modelos…", "fr": "Chargement des modèles…"},
    "wird-nur-jetzt-angezeigt-der-node-agent": {"en": "Shown only now — the node agent needs it at startup.", "de": "Wird nur jetzt angezeigt — der Node-Agent braucht ihn beim Start.", "es": "Se muestra solo ahora — el agente de node lo necesita al arrancar.", "fr": "Affiché une seule fois — l'agent de node en a besoin au démarrage."},
    "was-beim-registrieren-passiert": {"en": "What happens on registration", "de": "Was beim Registrieren passiert", "es": "Qué ocurre al registrarse", "fr": "Ce qui se passe à l'enregistrement"},
    "einmalig-sichtbar-sicher-speichern": {"en": "— shown only once, store it safely.", "de": "— einmalig sichtbar, sicher speichern.", "es": "— visible solo una vez, guárdalo bien.", "fr": "— visible une seule fois, conservez-le."},
    "node-agent-als-container-starten-mit-node": {"en": "Start the node agent as a container, with the node ID and API key.", "de": "Node-Agent als Container starten, mit Node-ID und API-Key.", "es": "Inicia el agente de node como contenedor, con el node ID y la API key.", "fr": "Démarrez l'agent de node en conteneur, avec l'ID du node et la clé API."},
    "der-agent-sendet-alle-30-s-einen-heartbeat": {"en": "The agent sends a heartbeat every 30 s — the node shows up in the community pool.", "de": "Der Agent sendet alle 30 s einen Heartbeat — die Node erscheint im Community-Pool.", "es": "El agente envía un heartbeat cada 30 s — el node aparece en el pool comunitario.", "fr": "L'agent envoie un heartbeat toutes les 30 s — le node apparaît dans le pool communautaire."},
    "anfragen-laufen-ueber-deine-gpu-70-der-job": {"en": "Requests run on your GPU. 70 % of job cost goes to you, 20 % to the platform, 10 % to the treasury.", "de": "Anfragen laufen über deine GPU. 70 % der Job-Kosten gehen an dich, 20 % an die Plattform, 10 % an die Treasury.", "es": "Las solicitudes se ejecutan en tu GPU. El 70 % del coste del job va a ti, 20 % a la plataforma, 10 % al treasury.", "fr": "Les requêtes tournent sur votre GPU. 70 % du coût du job vous revient, 20 % à la plateforme, 10 % à la trésorerie."},
    "zur-node-agent-anleitung": {"en": "Go to the node agent guide", "de": "Zur Node-Agent-Anleitung", "es": "Ir a la guía del agente de node", "fr": "Aller au guide de l'agent de node"},
    "meine-registrierten-nodes": {"en": "My registered nodes", "de": "Meine registrierten Nodes", "es": "Mis nodes registrados", "fr": "Mes nodes enregistrés"},
    "span-x-text-n-gpu-type-span-span-x-text-n": {
        "en": "<span x-text=\"n.gpu_type\"></span> · <span x-text=\"n.vram_gb\"></span> GB VRAM · <span class=\"mono\" x-text=\"n.node_url || '—'\"></span>",
        "de": "<span x-text=\"n.gpu_type\"></span> · <span x-text=\"n.vram_gb\"></span> GB VRAM · <span class=\"mono\" x-text=\"n.node_url || '—'\"></span>",
        "es": "<span x-text=\"n.gpu_type\"></span> · <span x-text=\"n.vram_gb\"></span> GB VRAM · <span class=\"mono\" x-text=\"n.node_url || '—'\"></span>",
        "fr": "<span x-text=\"n.gpu_type\"></span> · <span x-text=\"n.vram_gb\"></span> GB VRAM · <span class=\"mono\" x-text=\"n.node_url || '—'\"></span>",
        },
    "span-class-mono-x-text-n-hourly-rate-span": {
        "en": "<span class=\"mono\" x-text=\"n.hourly_rate\"></span> Credits/h · earned <span class=\"mono\" x-text=\"fmtCredits(n.earnings_total)\"></span> · last seen <span x-text=\"fmtDate(n.last_seen)\"></span>",
        "de": "<span class=\"mono\" x-text=\"n.hourly_rate\"></span> Credits/h · verdient <span class=\"mono\" x-text=\"fmtCredits(n.earnings_total)\"></span> · zuletzt gesehen <span x-text=\"fmtDate(n.last_seen)\"></span>",
        "es": "<span class=\"mono\" x-text=\"n.hourly_rate\"></span> Credits/h · ganado <span class=\"mono\" x-text=\"fmtCredits(n.earnings_total)\"></span> · visto por última vez <span x-text=\"fmtDate(n.last_seen)\"></span>",
        "fr": "<span class=\"mono\" x-text=\"n.hourly_rate\"></span> Credits/h · gagné <span class=\"mono\" x-text=\"fmtCredits(n.earnings_total)\"></span> · vu pour la dernière fois <span x-text=\"fmtDate(n.last_seen)\"></span>",
        },
    "standard-alle-lokal-keine-cloud": {"en": "Default (all local, no cloud)", "de": "Standard (alle lokal, keine Cloud)", "es": "Por defecto (todo local, sin cloud)", "fr": "Par défaut (tout local, pas de cloud)"},
    "nichts-freigegeben": {"en": "nothing allowed", "de": "nichts freigegeben", "es": "nada permitido", "fr": "rien d'autorisé"},
    "modell-whitelist-bearbeiten": {"en": "Edit model allow-list", "de": "Modell-Whitelist bearbeiten", "es": "Editar lista blanca de modelos", "fr": "Modifier la liste blanche"},
    "leere-auswahl-bedeutet-nichts-freigegeben": {
        "en": "An empty selection means: nothing allowed. \"Reset to default\" in the profile restores \"all local models\".",
        "de": "Leere Auswahl bedeutet: nichts freigegeben. Über „Auf Standard zurücksetzen\" im Profil gilt wieder „alle lokalen Modelle\".",
        "es": "Una selección vacía significa: nada permitido. «Restablecer valores por defecto» en el perfil vuelve a «todos los modelos locales».",
        "fr": "Une sélection vide signifie : rien d'autorisé. « Réinitialiser » dans le profil rétablit « tous les modèles locaux ».",
        },
    "noch-keine-node-registriert-das-formular": {"en": "No node registered yet — the form above is the first step.", "de": "Noch keine Node registriert — das Formular oben ist der erste Schritt.", "es": "Aún no hay ningún node registrado — el formulario de arriba es el primer paso.", "fr": "Aucun node enregistré — le formulaire ci-dessus est la première étape."},
    "modell-whitelist-fuer-span-x-text": {
        "en": "Model allow-list for <span x-text=\"selectedCount\"></span> node(s)",
        "de": "Modell-Whitelist für <span x-text=\"selectedCount\"></span> Node(s)",
        "es": "Lista blanca de modelos para <span x-text=\"selectedCount\"></span> node(s)",
        "fr": "Liste blanche pour <span x-text=\"selectedCount\"></span> node(s)",
        },
    "gilt-fuer-alle-ausgewaehlten-nodes-keine": {
        "en": "Applies to all selected nodes. No selection = nodes accept no models. Resetting to \"default\" (all local models) is currently not possible through the UI — see LANA-49.",
        "de": "Gilt für alle ausgewählten Nodes. Keine Auswahl = Nodes nehmen keine Modelle an. Ein Zurücksetzen auf \"Standard\" (alle lokalen Modelle) ist über die UI derzeit nicht möglich — siehe LANA-49.",
        "es": "Se aplica a todos los nodes seleccionados. Sin selección = los nodes no aceptan modelos. Volver a \"default\" (todos los modelos locales) aún no es posible desde la UI — ver LANA-49.",
        "fr": "S'applique à tous les nodes sélectionnés. Aucune sélection = les nodes n'acceptent aucun modèle. Le retour à « par défaut » (tous les modèles locaux) n'est pas encore possible via l'UI — voir LANA-49.",
        },
    "alle-lokalen": {"en": "All local", "de": "Alle lokalen", "es": "Todos los locales", "fr": "Tous les locaux"},
    "alle": {"en": "All", "de": "Alle", "es": "Todos", "fr": "Tous"},
    "keine": {"en": "None", "de": "Keine", "es": "Ninguno", "fr": "Aucun"},
    "lade-modelle": {"en": "Loading models…", "de": "Lade Modelle…", "es": "Cargando modelos…", "fr": "Chargement des modèles…"},

    # ============================================================ usage.html
    "welche-modelle-du-nutzt-und-wie-viele-token": {
        "en": "Which models you use and how many Token pass through. Aggregated server-side from every <code class=\"inline\">/v1/chat/completions</code> call.",
        "de": "Welche Modelle du nutzt und wie viele Token dabei durchlaufen. Aggregiert serverseitig aus jedem <code class=\"inline\">/v1/chat/completions</code>-Aufruf.",
        "es": "Qué modelos usas y cuántos Token pasan. Agregado en el servidor a partir de cada llamada a <code class=\"inline\">/v1/chat/completions</code>.",
        "fr": "Quels modèles vous utilisez et combien de Token circulent. Agrégé côté serveur à partir de chaque appel <code class=\"inline\">/v1/chat/completions</code>.",
        },
    "usage-konnte-nicht-geladen-werden": {"en": "Usage could not be loaded", "de": "Usage konnte nicht geladen werden", "es": "No se pudo cargar el consumo", "fr": "Impossible de charger l'usage"},
    "token-gesamt": {"en": "Token total", "de": "Token gesamt", "es": "Token totales", "fr": "Token au total"},
    "requests": {"en": "Requests", "de": "Requests", "es": "Requests", "fr": "Requests"},
    "verschiedene-modelle-verwendet": {"en": "different models used", "de": "verschiedene Modelle verwendet", "es": "modelos distintos usados", "fr": "modèles différents utilisés"},
    "verteilung": {"en": "Distribution", "de": "Verteilung", "es": "Distribución", "fr": "Répartition"},
    "token-je-modell": {"en": "Token per model", "de": "Token je Modell", "es": "Token por modelo", "fr": "Token par modèle"},
    "in-diesem-zeitraum-wurde-noch-nichts": {"en": "Nothing consumed in this period yet.", "de": "In diesem Zeitraum wurde noch nichts verbraucht.", "es": "Aún no se ha consumido nada en este periodo.", "fr": "Rien n'a encore été consommé sur cette période."},
    "a-href-chat-html-class-link-chat-oeffnen-a": {
        "en": "<a href=\"chat.html\" class=\"link\">Open chat</a> or switch the period to \"Total\".",
        "de": "<a href=\"chat.html\" class=\"link\">Chat öffnen</a> oder den Zeitraum auf „Gesamt“ stellen.",
        "es": "<a href=\"chat.html\" class=\"link\">Abrir chat</a> o cambiar el periodo a «Total».",
        "fr": "<a href=\"chat.html\" class=\"link\">Ouvrir le chat</a> ou passer la période à « Total ».",
        },
    "verlauf": {"en": "History", "de": "Verlauf", "es": "Evolución", "fr": "Historique"},
    "token-je-span-x-text-data-data-granularity": {
        "en": "Token per <span x-text=\"data && data.granularity === 'hour' ? 'hour' : 'day'\"></span>",
        "de": "Token je <span x-text=\"data && data.granularity === 'hour' ? 'Stunde' : 'Tag'\"></span>",
        "es": "Token por <span x-text=\"data && data.granularity === 'hour' ? 'hora' : 'día'\"></span>",
        "fr": "Token par <span x-text=\"data && data.granularity === 'hour' ? 'heure' : 'jour'\"></span>",
        },
    "leere-abschnitte-heissen-keine-anfrage": {"en": "Empty sections mean: no request.", "de": "Leere Abschnitte heißen: keine Anfrage.", "es": "Los tramos vacíos significan: ninguna solicitud.", "fr": "Les sections vides signifient : aucune requête."},
    "credits-verbraucht": {"en": "Credits consumed", "de": "Credits verbraucht", "es": "Credits consumidos", "fr": "Credits consommés"},
    "letzte-aktivitaet": {"en": "Last activity", "de": "Letzte Aktivität", "es": "Última actividad", "fr": "Dernière activité"},
    "letzte-requests": {"en": "Recent requests", "de": "Letzte Requests", "es": "Últimas solicitudes", "fr": "Dernières requêtes"},
    "keine-requests-in-diesem-zeitraum": {"en": "No requests in this period.", "de": "Keine Requests in diesem Zeitraum.", "es": "Sin solicitudes en este periodo.", "fr": "Aucune requête sur cette période."},
    "aggregation-pro-modell-zeitraum-und-request": {"en": "— aggregation per model, period and request.", "de": "— Aggregation pro Modell, Zeitraum und Request.", "es": "— agregación por modelo, periodo y solicitud.", "fr": "— agrégation par modèle, période et requête."},
    "prompt": {"en": "Prompt", "de": "Prompt", "es": "Prompt", "fr": "Prompt"},
    "completion": {"en": "Completion", "de": "Completion", "es": "Completion", "fr": "Completion"},

    # ====================================================== admin-usage.html
    "verbrauch-aller-nutzer": {"en": "Consumption of all users", "de": "Verbrauch aller Nutzer", "es": "Consumo de todos los usuarios", "fr": "Consommation de tous les utilisateurs"},
    "token-und-credits-pro-nutzer-und-modell-die": {
        "en": "Token and Credits per user and model — the admin view of <code class=\"inline\">GET /admin/usage</code>. Heaviest users first.",
        "de": "Token und Credits pro Nutzer und Modell — die Admin-Sicht auf <code class=\"inline\">GET /admin/usage</code>. Schwerste Nutzer zuerst.",
        "es": "Token y Credits por usuario y modelo — la vista de admin de <code class=\"inline\">GET /admin/usage</code>. Usuarios más pesados primero.",
        "fr": "Token et Credits par utilisateur et modèle — la vue admin de <code class=\"inline\">GET /admin/usage</code>. Utilisateurs les plus lourds d'abord.",
    },
    "admin-rolle-erforderlich": {"en": "Admin role required", "de": "Admin-Rolle erforderlich", "es": "Se requiere rol de admin", "fr": "Rôle admin requis"},
    "dieser-bereich-listet-die-nutzung-aller": {
        "en": "This area lists the usage of all accounts and is limited to <code class=\"inline\">role = admin</code>. Your role: <span class=\"mono\" x-text=\"(Auth.currentUser() || {}).role || 'both'\"></span>. Your own usage is under <a href=\"usage.html\" class=\"link\">Usage</a>.",
        "de": "Dieser Bereich listet die Nutzung aller Konten und ist auf <code class=\"inline\">role = admin</code> beschränkt. Deine Rolle: <span class=\"mono\" x-text=\"(Auth.currentUser() || {}).role || 'both'\"></span>. Die eigene Nutzung steht unter <a href=\"usage.html\" class=\"link\">Usage</a>.",
        "es": "Esta sección lista el consumo de todas las cuentas y está limitada a <code class=\"inline\">role = admin</code>. Tu rol: <span class=\"mono\" x-text=\"(Auth.currentUser() || {}).role || 'both'\"></span>. Tu propio consumo está en <a href=\"usage.html\" class=\"link\">Usage</a>.",
        "fr": "Cette section liste l'usage de tous les comptes et est réservée à <code class=\"inline\">role = admin</code>. Votre rôle : <span class=\"mono\" x-text=\"(Auth.currentUser() || {}).role || 'both'\"></span>. Votre propre usage se trouve dans <a href=\"usage.html\" class=\"link\">Usage</a>.",
        },
    "verbrauch-konnte-nicht-geladen-werden": {"en": "Consumption could not be loaded", "de": "Verbrauch konnte nicht geladen werden", "es": "No se pudo cargar el consumo", "fr": "Impossible de charger la consommation"},
    "nutzende-konten": {"en": "Active accounts", "de": "Nutzende Konten", "es": "Cuentas con actividad", "fr": "Comptes actifs"},
    "verbrauch-je-nutzer": {"en": "Consumption per user", "de": "Verbrauch je Nutzer", "es": "Consumo por usuario", "fr": "Consommation par utilisateur"},
    "in-diesem-zeitraum-hat-niemand-verbraucht": {"en": "Nobody consumed anything in this period.", "de": "In diesem Zeitraum hat niemand verbraucht.", "es": "Nadie ha consumido nada en este periodo.", "fr": "Personne n'a consommé sur cette période."},
    "zeitraum-auf-gesamt-stellen-oder-inaktive": {"en": "Switch the period to \"Total\" or show inactive accounts.", "de": "Zeitraum auf „Gesamt“ stellen oder inaktive Konten einblenden.", "es": "Cambia el periodo a «Total» o muestra cuentas inactivas.", "fr": "Passez la période à « Total » ou affichez les comptes inactifs."},
    "dieselbe-aggregation-wie": {"en": "— the same aggregation as", "de": "— dieselbe Aggregation wie", "es": "— la misma agregación que", "fr": "— la même agrégation que"},
    "nutzer": {"en": "User", "de": "Nutzer", "es": "Usuario", "fr": "Utilisateur"},
    "alle-nutzer": {"en": "All users", "de": "Alle Nutzer", "es": "Todos los usuarios", "fr": "Tous les utilisateurs"},
    "nach-verbrauch-sortiert": {"en": "sorted by consumption", "de": "nach Verbrauch sortiert", "es": "ordenado por consumo", "fr": "trié par consommation"},
    "zeitraum": {"en": "Period", "de": "Zeitraum", "es": "Periodo", "fr": "Période"},
    "modelle": {"en": "Models", "de": "Modelle", "es": "Modelos", "fr": "Modèles"},
    "anteil": {"en": "share", "de": "Anteil", "es": "cuota", "fr": "part"},
    "keine-nutzung": {"en": "no usage", "de": "keine Nutzung", "es": "sin consumo", "fr": "aucun usage"},
    "admin.credits_system": {"en": "Credits system", "de": "Credits-System", "es": "Sistema de créditos", "fr": "Système de crédits"},
    "admin.quota": {"en": "Quota", "de": "Quota", "es": "Cuota", "fr": "Quota"},

    # ============================================================ Portal-Adresse, Besitzer (19.11.2026)
    "portal-adresse": {
        "en": "Portal address",
        "de": "Portal-Adresse",
        "es": "Dirección del portal",
        "fr": "Adresse du portail",
    },
    "portal-adresse-hilfe": {
        "en": "The address other machines use to reach this portal, for example https://comesh.example.com. Install commands and the client endpoint are built from it. Empty means: derived from the current request, which is only correct on the portal host itself.",
        "de": "Die Adresse, unter der andere Rechner dieses Portal erreichen, zum Beispiel https://comesh.example.com. Installationsbefehle und die Verbindungsadresse werden daraus gebaut. Leer heißt: aus der jeweiligen Anfrage abgeleitet — das stimmt nur auf dem Portal-Host selbst.",
        "es": "La dirección con la que otros equipos alcanzan este portal, por ejemplo https://comesh.example.com. Los comandos de instalación y la dirección de conexión se construyen a partir de ella. Vacío significa: derivada de la petición actual, lo que solo es correcto en el propio host del portal.",
        "fr": "L'adresse avec laquelle d'autres machines atteignent ce portail, par exemple https://comesh.example.com. Les commandes d'installation et l'adresse de connexion en sont dérivées. Vide signifie : dérivée de la requête en cours, ce qui n'est correct que sur l'hôte du portail.",
    },
    "portal-adresse-gespeichert": {
        "en": "Portal address saved.",
        "de": "Portal-Adresse gespeichert.",
        "es": "Dirección del portal guardada.",
        "fr": "Adresse du portail enregistrée.",
    },
    "verbindungsendpunkt": {
        "en": "Client endpoint",
        "de": "Verbindungsadresse",
        "es": "Dirección de conexión",
        "fr": "Adresse de connexion",
    },
    "verbindungsendpunkt-hilfe": {
        "en": "Enter this address as the base URL in an OpenAI-compatible client.",
        "de": "Diese Adresse in einem OpenAI-kompatiblen Client als Basis-URL eintragen.",
        "es": "Introduce esta dirección como URL base en un cliente compatible con OpenAI.",
        "fr": "Saisissez cette adresse comme URL de base dans un client compatible OpenAI.",
    },
    "besitzer-aendern": {
        "en": "Change owner",
        "de": "Besitzer ändern",
        "es": "Cambiar propietario",
        "fr": "Changer de propriétaire",
    },
    "besitzer-email": {
        "en": "New owner (email)",
        "de": "Neuer Besitzer (E-Mail)",
        "es": "Nuevo propietario (correo)",
        "fr": "Nouveau propriétaire (e-mail)",
    },
    "besitzer-geaendert": {
        "en": "Owner changed.",
        "de": "Besitzer geändert.",
        "es": "Propietario cambiado.",
        "fr": "Propriétaire modifié.",
    },

    "installationsbefehle-und-verbindungsadresse": {
        "en": "Install commands and client endpoint",
        "de": "Installationsbefehle und Verbindungsadresse",
        "es": "Comandos de instalación y dirección de conexión",
        "fr": "Commandes d'installation et adresse de connexion",
    },
    "wirksam": {
        "en": "In effect:",
        "de": "Wirksam:",
        "es": "En vigor:",
        "fr": "En vigueur :",
    },
    "node.contribute.pointer": {
        "en": "The complete install commands are collected on <a class=\"link\" href=\"agent.html\">Set up the node agent</a> — for Windows, macOS and Linux, including the key, autostart and uninstall. Only what you need for registration is here.",
        "de": "Die vollständigen Installationsbefehle stehen gesammelt auf <a class=\"link\" href=\"agent.html\">Node-Agent einrichten</a> — für Windows, macOS und Linux, mit Schlüssel, Autostart und Deinstallation. Hier steht nur, was du zur Registrierung brauchst.",
        "es": "Los comandos de instalación completos están reunidos en <a class=\"link\" href=\"agent.html\">Configurar el node agent</a>: para Windows, macOS y Linux, con clave, arranque automático y desinstalación. Aquí solo está lo necesario para el registro.",
        "fr": "Les commandes d'installation complètes sont réunies sur <a class=\"link\" href=\"agent.html\">Configurer le node agent</a> — pour Windows, macOS et Linux, avec la clé, le démarrage automatique et la désinstallation. Ici, seul ce qui est nécessaire à l'enregistrement.",
    },
    "einstellungen-dieser-node": {
        "en": "Settings of this node",
        "de": "Einstellungen dieser Node",
        "es": "Ajustes de este nodo",
        "fr": "Réglages de ce node",
    },
    "name": {
        "en": "Name", "de": "Name", "es": "Nombre", "fr": "Nom",
    },
    "stundensatz": {
        "en": "Hourly rate", "de": "Stundensatz", "es": "Tarifa por hora", "fr": "Tarif horaire",
    },
    "verfuegbarkeit": {
        "en": "Availability", "de": "Verfügbarkeit", "es": "Disponibilidad", "fr": "Disponibilité",
    },
    "dauerbetrieb": {
        "en": "Always on", "de": "Dauerbetrieb", "es": "Funcionamiento continuo", "fr": "En continu",
    },
    "zeitweise": {
        "en": "Part time", "de": "zeitweise", "es": "Por temporadas", "fr": "Par intermittence",
    },
    "beschreibung": {
        "en": "Description", "de": "Beschreibung", "es": "Descripción", "fr": "Description",
    },
    "fehler": {
        "en": "Error", "de": "Fehler", "es": "Error", "fr": "Erreur",
    },
    "konto-nicht-gefunden": {
        "en": "Account not found:",
        "de": "Konto nicht gefunden:",
        "es": "Cuenta no encontrada:",
        "fr": "Compte introuvable :",
    },

    "node.contribute.container_hint": {
        "en": "This is the way for a single machine. For permanent operation as a container on your own server see <a class=\"link\" href=\"agent.html\">Set up the node agent</a> (build image, start container).",
        "de": "Das ist der Weg für einen einzelnen Rechner. Für den Dauerbetrieb als Container auf einem eigenen Server siehe <a class=\"link\" href=\"agent.html\">Node-Agent einrichten</a> (Image bauen, Container starten).",
        "es": "Este es el camino para un solo equipo. Para el funcionamiento continuo como contenedor en un servidor propio, consulta <a class=\"link\" href=\"agent.html\">Configurar el node agent</a> (crear imagen, iniciar contenedor).",
        "fr": "C'est la voie pour une machine unique. Pour un fonctionnement continu en conteneur sur votre propre serveur, voir <a class=\"link\" href=\"agent.html\">Configurer le node agent</a> (construire l'image, démarrer le conteneur).",
    },
    "agent.installer_hint": {
        "en": "This page is about running the agent as a container. To simply install it on a Windows, macOS or Linux machine, use the installer under <a class=\"link\" href=\"nodes.html#beitragen\">My nodes &rarr; Contribute</a>.",
        "de": "Diese Seite beschreibt den Betrieb als Container. Wer den Agenten einfach auf einem Windows-, macOS- oder Linux-Rechner installieren will, nimmt den Installer unter <a class=\"link\" href=\"nodes.html#beitragen\">Meine Nodes &rarr; Beitragen</a>.",
        "es": "Esta página describe el funcionamiento como contenedor. Para instalar el agente simplemente en un equipo Windows, macOS o Linux, usa el instalador en <a class=\"link\" href=\"nodes.html#beitragen\">Mis nodos &rarr; Contribuir</a>.",
        "fr": "Cette page décrit l'exploitation en conteneur. Pour simplement installer l'agent sur une machine Windows, macOS ou Linux, utilisez l'installateur sous <a class=\"link\" href=\"nodes.html#beitragen\">Mes nodes &rarr; Contribuer</a>.",
    },

    "verbindungsendpunkt-klienten": {
        "en": "OpenAI-compatible clients take <code class=\"inline\">/v1</code> as the base URL. Claude Code and other Anthropic clients append <code class=\"inline\">/v1/messages</code> themselves — enter the address <b>without</b> <code class=\"inline\">/v1</code> there.",
        "de": "OpenAI-kompatible Clients bekommen <code class=\"inline\">/v1</code> als Basis-URL. Claude Code und andere Anthropic-Clients hängen <code class=\"inline\">/v1/messages</code> selbst an — dort die Adresse <b>ohne</b> <code class=\"inline\">/v1</code> eintragen.",
        "es": "Los clientes compatibles con OpenAI usan <code class=\"inline\">/v1</code> como URL base. Claude Code y otros clientes de Anthropic añaden <code class=\"inline\">/v1/messages</code> por su cuenta: ahí se introduce la dirección <b>sin</b> <code class=\"inline\">/v1</code>.",
        "fr": "Les clients compatibles OpenAI prennent <code class=\"inline\">/v1</code> comme URL de base. Claude Code et les autres clients Anthropic ajoutent <code class=\"inline\">/v1/messages</code> eux-mêmes : y saisir l'adresse <b>sans</b> <code class=\"inline\">/v1</code>.",
    },

    "uebersetzungstabelle": {
        "en": "Name mapping",
        "de": "Übersetzungstabelle",
        "es": "Tabla de equivalencias",
        "fr": "Table de correspondance",
    },
    "uebersetzungstabelle-hilfe": {
        "en": "Which identifier in a Claude client belongs to which model.",
        "de": "Welche Kennung in einem Claude-Client zu welchem Modell gehört.",
        "es": "Qué identificador en un cliente Claude corresponde a qué modelo.",
        "fr": "Quel identifiant dans un client Claude correspond à quel modèle.",
    },
    "kennung": {
        "en": "Identifier", "de": "Kennung", "es": "Identificador", "fr": "Identifiant",
    },
    "modell-spalte": {
        "en": "Model", "de": "Modell", "es": "Modelo", "fr": "Modèle",
    },

    "mcp-titel": {
        "en": "Claude as MCP tool server",
        "de": "Claude als MCP-Werkzeugserver",
        "es": "Claude como servidor de herramientas MCP",
        "fr": "Claude comme serveur d'outils MCP",
    },
    "mcp-hilfe": {
        "en": "No download, no local installation: Claude connects to this address and uses the tools list_models, ask and whoami. Everyone signs in with their own account key.",
        "de": "Kein Download, keine lokale Installation: Claude verbindet sich mit dieser Adresse und nutzt die Werkzeuge list_models, ask und whoami. Jeder meldet sich mit seinem eigenen Konto-Schlüssel an.",
        "es": "Sin descarga ni instalación local: Claude se conecta a esta dirección y usa las herramientas list_models, ask y whoami. Cada persona inicia sesión con su propia clave de cuenta.",
        "fr": "Aucun téléchargement, aucune installation locale : Claude se connecte à cette adresse et utilise les outils list_models, ask et whoami. Chacun se connecte avec sa propre clé de compte.",
    },
    "mcp-kopieren": {
        "en": "Copy", "de": "Kopieren", "es": "Copiar", "fr": "Copier",
    },

    "mcp-eyebrow": {"en": "MCP", "de": "MCP", "es": "MCP", "fr": "MCP"},
    "mcp-desktop-url-titel": {
        "en": "Claude Desktop, claude.ai and Cowork",
        "de": "Claude Desktop, claude.ai und Cowork",
        "es": "Claude Desktop, claude.ai y Cowork",
        "fr": "Claude Desktop, claude.ai et Cowork",
    },
    "mcp-url-titel": {
        "en": "MCP server address",
        "de": "MCP-Server-Adresse",
        "es": "Dirección del servidor MCP",
        "fr": "Adresse du serveur MCP",
    },
    "mcp-desktop-schritte": {
        "en": "1. Settings → Connectors → Add → custom connector (Web).\n2. Enter a name and paste the address above, then Continue.\n3. Authentication: choose \"No sign in\".\n4. Request header: name Authorization, value Bearer <your account key>.\n5. Add. Claude connects from Anthropic's cloud, so the address must be publicly reachable on port 443.",
        "de": "1. Einstellungen → Konnektoren → Hinzufügen → benutzerdefinierter Konnektor (Web).\n2. Namen eintragen, die Adresse oben einfügen, dann auf „Weiter\".\n3. Anmeldung: „Kein Anmelden\" wählen.\n4. Request header: Name Authorization, Wert Bearer <dein Konto-Schlüssel>.\n5. Hinzufügen. Claude verbindet sich aus der Anthropic-Cloud — die Adresse muss öffentlich auf Port 443 erreichbar sein.",
        "es": "1. Ajustes → Conectores → Añadir → conector propio (Web).\n2. Introducir un nombre, pegar la dirección de arriba y pulsar Continuar.\n3. Autenticación: elegir \"Sin inicio de sesión\".\n4. Request header: nombre Authorization, valor Bearer <tu clave de cuenta>.\n5. Añadir. Claude se conecta desde la nube de Anthropic, así que la dirección debe ser accesible públicamente en el puerto 443.",
        "fr": "1. Réglages → Connecteurs → Ajouter → connecteur personnalisé (Web).\n2. Saisir un nom, coller l'adresse ci-dessus, puis Continuer.\n3. Authentification : choisir « Aucune connexion ».\n4. Request header : nom Authorization, valeur Bearer <votre clé de compte>.\n5. Ajouter. Claude se connecte depuis le cloud d'Anthropic : l'adresse doit être accessible publiquement sur le port 443.",
    },

    "mcp-code-titel": {
        "en": "Claude Code (CLI)", "de": "Claude Code (Kommandozeile)",
        "es": "Claude Code (CLI)", "fr": "Claude Code (CLI)",
    },
    "mcp-desktop-titel": {
        "en": "Only for clients without connector support (config file)",
        "de": "Nur für Clients ohne Konnektor-Unterstützung (Konfigurationsdatei)",
        "es": "Solo para clientes sin soporte de conectores (archivo de configuración)",
        "fr": "Uniquement pour les clients sans prise en charge des connecteurs (fichier de configuration)",
    },
    "mcp-desktop-hilfe": {
        "en": "Clients that cannot take an address with their own header need the mcp-remote helper; Node.js must be installed. Paste the block into claude_desktop_config.json (Settings → Developer → Edit Config) and restart Claude completely.",
        "de": "Clients, die keine Adresse mit eigener Kopfzeile annehmen, brauchen das Hilfspaket mcp-remote; Node.js muss installiert sein. Den Block in claude_desktop_config.json eintragen (Einstellungen → Developer → Edit Config) und Claude komplett neu starten.",
        "es": "Los clientes que no aceptan una dirección con cabecera propia necesitan el ayudante mcp-remote; Node.js debe estar instalado. Pegar el bloque en claude_desktop_config.json (Ajustes → Developer → Edit Config) y reiniciar Claude por completo.",
        "fr": "Les clients qui n'acceptent pas d'adresse avec en-tête propre ont besoin de l'assistant mcp-remote ; Node.js doit être installé. Coller le bloc dans claude_desktop_config.json (Réglages → Developer → Edit Config) et redémarrer Claude complètement.",
    },
    "mcp-schluessel-hinweis": {
        "en": "Every user signs in with their own account key (profile page). A shared key shares credits, permissions and billing — do not pass it on.",
        "de": "Jeder Nutzer meldet sich mit seinem eigenen Konto-Schlüssel an (Profilseite). Ein gemeinsamer Schlüssel teilt Guthaben, Rechte und Abrechnung — nicht weitergeben.",
        "es": "Cada persona inicia sesión con su propia clave de cuenta (página de perfil). Una clave compartida comparte saldo, permisos y facturación: no la reenvíes.",
        "fr": "Chaque personne se connecte avec sa propre clé de compte (page de profil). Une clé partagée partage crédits, droits et facturation — ne la transmettez pas.",
    },

    "alias-ziele-titel": {
        "en": "Which model each Claude name uses",
        "de": "Welches Modell hinter welchem Claude-Namen steckt",
        "es": "Qué modelo usa cada nombre de Claude",
        "fr": "Quel modèle se cache derrière chaque nom Claude",
    },
    "alias-ziele-hilfe": {
        "en": "Claude only offers claude-sonnet-4-5, claude-opus-4-1 and Haiku 4.5 in its picker — the readable identifiers never appear there. Give each name its own model here, otherwise all three lead to the same one.",
        "de": "Claude bietet in der Auswahl nur claude-sonnet-4-5, claude-opus-4-1 und Haiku 4.5 an — die lesbaren Kennungen erscheinen dort nie. Gib jedem Namen hier ein eigenes Modell, sonst landen alle drei beim selben.",
        "es": "Claude solo ofrece claude-sonnet-4-5, claude-opus-4-1 y Haiku 4.5 en su selector — los identificadores legibles nunca aparecen ahí. Asigna aquí un modelo propio a cada nombre, si no los tres acaban en el mismo.",
        "fr": "Claude ne propose que claude-sonnet-4-5, claude-opus-4-1 et Haiku 4.5 dans son sélecteur — les identifiants lisibles n'y apparaissent jamais. Donnez ici un modèle propre à chaque nom, sinon les trois aboutissent au même.",
    },
    "alias-ziele-speichern": {
        "en": "Save", "de": "Speichern", "es": "Guardar", "fr": "Enregistrer",
    },
    "alias-ziele-leer": {
        "en": "Same as default", "de": "Wie Standard", "es": "Como predeterminado",
        "fr": "Comme par défaut",
    },
    "alias-ziele-nicht-im-katalog": {
        "en": "(not in catalogue)",
        "de": "(nicht im Katalog)",
        "es": "(no está en el catálogo)",
        "fr": "(absent du catalogue)",
    },
}
