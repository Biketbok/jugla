/* Formulaire de contact des nouveaux designs : envoi vers /contact.php
   (mêmes champs que l'ancien formulaire : nom, email, combustible,
   telephone, message, champ piège site_web, horodatage t). */
(function () {
  var debut = Date.now();
  var TEL = '06 37 44 78 03';
  function echapper(t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form.classList || !form.classList.contains('jf-form')) return;
    e.preventDefault();
    var zone = form.querySelector('.jf-message');
    var bouton = form.querySelector('button[type="submit"]');
    var champs = form.querySelectorAll('[required]');
    var manquants = [];
    for (var i = 0; i < champs.length; i++) {
      var c = champs[i];
      var vide = !c.value.trim();
      var invalide = c.type === 'email' && !vide && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.value.trim());
      c.setAttribute('aria-invalid', vide || invalide ? 'true' : 'false');
      if (vide || invalide) {
        var l = form.querySelector('label[for="' + c.id + '"]');
        manquants.push((l ? l.textContent : c.name) + (invalide ? ' (adresse invalide)' : ''));
      }
    }
    if (manquants.length) {
      zone.className = 'jf-message jf-erreur';
      zone.innerHTML = '<p>Merci de compléter : ' + manquants.map(echapper).join(', ') + '.</p>';
      return;
    }
    var donnees = new FormData(form);
    donnees.set('t', String(debut));
    bouton.disabled = true;
    zone.className = 'jf-message';
    zone.textContent = 'Envoi en cours…';
    fetch('/contact.php', { method: 'POST', body: donnees, credentials: 'same-origin' })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (r) {
        if (r && r.ok) {
          form.outerHTML = '<div class="jf-message jf-succes" role="status"><p>' + echapper(r.message) + '</p></div>';
        } else {
          bouton.disabled = false;
          zone.className = 'jf-message jf-erreur';
          zone.innerHTML = '<p>' + echapper((r && r.message) || ("L'envoi a échoué. Appelez-nous au " + TEL + '.')) + '</p>';
        }
      })
      .catch(function () {
        bouton.disabled = false;
        zone.className = 'jf-message jf-erreur';
        zone.innerHTML = "<p>L'envoi a échoué (connexion). Réessayez, ou appelez-nous au " + TEL + '.</p>';
      });
  });
})();
