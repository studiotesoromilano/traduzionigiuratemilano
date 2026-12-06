/* Studio TesoroMilano – static-site enquiry assistant. No server submissions. */
(function () {
  'use strict';
  const EMAIL = 'studiotesoromilano@gmail.com';
  const dialog = document.getElementById('quote-enquiry');
  const dialogForm = document.getElementById('quote-form');
  const standaloneForm = document.getElementById('contact-form');
  let returnFocus = null;

  function field(form, name) {
    const el = form.elements.namedItem(name);
    return el && 'value' in el ? String(el.value).trim() : '';
  }
  function details(form) {
    return [
      'SWORN TRANSLATION ASSESSMENT — Studio TesoroMilano',
      'From: traduzionigiuratemilano.com', '',
      'Name: ' + (field(form, 'name') || 'Not provided'),
      'Reply-to email: ' + field(form, 'email'),
      'Requested service: ' + field(form, 'service'),
      'Issuing country and document language: ' + (field(form, 'country') || 'To be confirmed'),
      'Needed by: ' + (field(form, 'deadline') || 'To be confirmed'),
      'Collection: ' + (field(form, 'collection') || 'To be confirmed'),
      '', 'Intended use and details:', field(form, 'details') || 'To be confirmed', '',
      'I understand that sending this email does not guarantee availability, completion time or rental acceptance.'
    ].join('\n');
  }
  function validate(form, status) {
    if (!form.checkValidity()) {
      if (typeof form.reportValidity === 'function') form.reportValidity();
      status.textContent = 'Please supply a valid email address and choose a service.';
      return false;
    }
    return true;
  }
  async function copy(value) {
    if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
      try { await navigator.clipboard.writeText(value); return true; } catch (_) { /* fallback */ }
    }
    const temp = document.createElement('textarea');
    temp.value = value;
    temp.setAttribute('readonly', '');
    temp.style.cssText = 'position:fixed;left:-10000px;top:0;';
    document.body.appendChild(temp);
    temp.focus(); temp.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (_) { ok = false; }
    temp.remove();
    return ok;
  }
  function attachForm(form, ids) {
    if (!form) return;
    const status = document.getElementById(ids.status);
    const previewWrap = document.getElementById(ids.manual);
    const preview = document.getElementById(ids.preview);
    const emailButton = document.getElementById(ids.emailButton);
    const copyButton = document.getElementById(ids.copyButton);
    const addressButton = document.getElementById(ids.addressButton);
    if (!status || !previewWrap || !preview || !emailButton || !copyButton || !addressButton) return;
    // Prevent accidental navigation or submission when users hit Enter.
    form.addEventListener('submit', event => { event.preventDefault(); emailButton.click(); });
    const show = () => { preview.value = details(form); previewWrap.hidden = false; };
    emailButton.addEventListener('click', () => {
      if (!validate(form,status)) return;
      show();
      const subject = 'Sworn translation assessment — ' + field(form,'service');
      status.textContent = 'Your email draft is prepared. Please press Send in your email app. If nothing opens, copy the enquiry below and send it manually.';
      window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(preview.value);
    });
    copyButton.addEventListener('click', async () => {
      if (!validate(form,status)) return;
      show();
      const ok = await copy(preview.value);
      status.textContent = ok ? 'Copied. Paste into your email provider and send to the address shown below.' : 'Select the enquiry text below, copy it manually and email it to us.';
      if (!ok) { preview.focus(); preview.select(); }
    });
    addressButton.addEventListener('click', async () => {
      status.textContent = (await copy(EMAIL)) ? 'Email address copied.' : 'Email address: ' + EMAIL;
    });
  }
  attachForm(dialogForm, {
    status:'quote-status',manual:'quote-manual',preview:'quote-preview',
    emailButton:'quote-open-email',copyButton:'quote-copy',addressButton:'quote-copy-email'
  });
  attachForm(standaloneForm, {
    status:'contact-status',manual:'contact-manual',preview:'contact-preview',
    emailButton:'contact-open-email',copyButton:'contact-copy',addressButton:'contact-copy-email'
  });
  if (!dialog || !dialogForm) return;
  const closeButton = document.getElementById('quote-close');
  function close() {
    if (dialog.open && typeof dialog.close === 'function') dialog.close();
    else {dialog.removeAttribute('open'); dialog.classList.remove('quote-fallback-open');}
    document.body.classList.remove('quote-open');
    if (returnFocus && typeof returnFocus.focus === 'function') returnFocus.focus();
  }
  document.addEventListener('click', event => {
    const a=event.target.closest && event.target.closest('a[data-quote-trigger]');
    if (!a) return;
    // Progressive enhancement: if the dialog API is missing, open the real contact page.
    if (typeof dialog.showModal !== 'function') return;
    event.preventDefault();
    returnFocus=a;
    const service=dialogForm.elements.namedItem('service');
    const preset=a.getAttribute('data-quote-service') || '';
    if (preset && service && Array.from(service.options).some(o=>o.value===preset)) service.value=preset;
    document.getElementById('quote-status').textContent='';
    document.getElementById('quote-manual').hidden=true;
    if (!dialog.open) dialog.showModal();
    document.body.classList.add('quote-open');
    const first=dialogForm.elements.namedItem('name');
    if (first) first.focus();
  });
  if (closeButton) closeButton.addEventListener('click',close);
  dialog.addEventListener('cancel',()=>document.body.classList.remove('quote-open'));
  dialog.addEventListener('close',()=>{
    document.body.classList.remove('quote-open');
    if (returnFocus && typeof returnFocus.focus==='function') returnFocus.focus();
  });
  dialog.addEventListener('click',event=>{if(event.target===dialog)close();});
})();
