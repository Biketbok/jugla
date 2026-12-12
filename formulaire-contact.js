/* Formulaire de contact : remplace l'envoi Divi (admin-ajax WordPress, mort en statique)
   par un envoi vers /contact.php. Écoute en phase de capture pour passer avant le
   gestionnaire jQuery de Divi, qui n'est alors jamais appelé. */
(function () {
  var debut = Date.now();
  var TEL = '06 37 44 78 03';

  function messageDivi(conteneur, html) {
    var zones = conteneur.querySelectorAll('.et-pb-contact-message');
    for (var i = 0; i < zones.length; i++) zones[i].innerHTML = '';
    if (zones[0]) zones[0].innerHTML = html;
  }

  function echapper(t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.classList || !form.classList.contains('et_pb_contact_form')) return;
    e.preventDefault();
    e.stopImmediatePropagation();

    var conteneur = form.closest('.et_pb_contact_form_container') || form.parentNode;
    var bouton = form.querySelector('button[type="submit"]');
    if (bouton && bouton.disabled) return;

    var champs = {
      nom: form.querySelector('[data-original_id="nom"]'),
      email: form.querySelector('[data-original_id="mail"]'),
      combustible: form.querySelector('[data-original_id="combustible"]'),
      telephone: form.querySelector('[data-field_type="input"][id*="phone"]'),
      message: form.querySelector('[data-original_id="message"]')
    };
    var libelles = {
      nom: 'Votre Nom et prénom', email: 'Email', combustible: 'Quel combustible vous intéresse ?',
      telephone: 'Un numéro de téléphone', message: 'Votre demande, commande, question...'
    };

    var manquants = [], donnees = new FormData();
    Object.keys(champs).forEach(function (cle) {
      var el = champs[cle];
      var v = el ? el.value.trim() : '';
      if (el) el.classList.remove('et_contact_error');
      if (!v) { manquants.push(libelles[cle]); if (el) el.classList.add('et_contact_error'); }
      donnees.append(cle, v);
    });
    var piege = form.querySelector('input[name="site_web"]');
    donnees.append('site_web', piege ? piege.value : '');
    donnees.append('t', String(debut));

    var erreurs = '';
    if (manquants.length) {
      erreurs = '<p>Veuillez remplir les champs suivants :</p><ul><li>' + manquants.map(echapper).join('</li><li>') + '</li></ul>';
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(champs.email.value.trim())) {
      champs.email.classList.add('et_contact_error');
      erreurs = '<p>Adresse e-mail invalide.</p>';
    } else if (!/^[0-9 .+\-()]{6,40}$/.test(champs.telephone.value.trim())) {
      champs.telephone.classList.add('et_contact_error');
      erreurs = '<p>Numéro de téléphone invalide (chiffres uniquement).</p>';
    }
    if (erreurs) { messageDivi(conteneur, erreurs); return; }

    if (bouton) { bouton.disabled = true; bouton.dataset.texte = bouton.textContent; bouton.textContent = 'Envoi en cours…'; }
    messageDivi(conteneur, '');

    fetch('/contact.php', { method: 'POST', body: donnees, credentials: 'same-origin' })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (r) {
        if (r && r.ok) {
          form.parentNode.style.display = 'none';
          messageDivi(conteneur, '<p>' + echapper(r.message) + '</p>');
          if (conteneur.scrollIntoView) conteneur.scrollIntoView({ block: 'center', behavior: 'smooth' });
        } else {
          messageDivi(conteneur, '<p>' + echapper((r && r.message) || ("L'envoi a échoué. Appelez-nous au " + TEL + '.')) + '</p>');
        }
      })
      .catch(function () {
        messageDivi(conteneur, "<p>L'envoi a échoué (connexion). Réessayez, ou appelez-nous au " + TEL + '.</p>');
      })
      .then(function () {
        if (bouton) { bouton.disabled = false; bouton.textContent = bouton.dataset.texte || 'Envoyer la demande'; }
      });
  }, true);
})();
