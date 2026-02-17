(function(){
  const creds = {
    admin: { username: 'admin', password: 'admin123' },
    user:  { username: 'user',  password: 'user123'  },
    guest: { username: 'guest', password: 'guest123' }
  };

  function showMsg(el, text, ok){
    el.textContent = text;
    el.style.color = ok ? 'green' : '#b00020';
  }

  document.addEventListener('submit', function(e){
    if(e.target && e.target.id === 'loginForm'){
      e.preventDefault();
      const form = e.target;
      const role = form.dataset.role || 'guest';
      const username = form.username.value.trim();
      const password = form.password.value;
      const msgEl = form.querySelector('#msg');

      const expected = creds[role];
      if (username === expected.username && password === expected.password) {
        showMsg(msgEl, `Signed in as ${role}.`, true);
        if (role === 'admin') {
          window.location.href = 'admin_dashboard.html';
        }
      } else {
        showMsg(msgEl, 'Invalid credentials.', false);
      }
    }
  });
})();