(() => {
  const endpoint = 'https://justashley-api.goldenk9.net/request';
  for (const form of document.querySelectorAll('.request-form')) {
    form.action = endpoint;
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const button = form.querySelector('button[type="submit"]');
      const status = document.createElement('p');
      status.className = 'request-status';
      status.setAttribute('role','status');
      const old = form.querySelector('.request-status');
      if (old) old.remove();
      button.disabled = true;
      const original = button.textContent;
      button.textContent = 'Sending…';
      try {
        const body = new URLSearchParams(new FormData(form));
        const response = await fetch(endpoint, {
          method: 'POST',
          headers: {'Content-Type':'application/x-www-form-urlencoded;charset=UTF-8'},
          body,
          credentials: 'omit'
        });
        const data = await response.json().catch(() => ({}));
        if (!response.ok) throw new Error(data.error || 'Request could not be submitted.');
        status.textContent = 'Request received. Reference ' + (data.reference || 'JA-RECEIVED') + '.';
        form.reset();
      } catch (error) {
        status.textContent = error && error.message ? error.message : 'Request could not be submitted. Please try again.';
      } finally {
        button.disabled = false;
        button.textContent = original;
        button.insertAdjacentElement('afterend', status);
      }
    });
  }
})();
