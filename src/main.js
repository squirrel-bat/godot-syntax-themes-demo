window.addEventListener('load', () => {
  const isDark = JSON.parse(
    localStorage.getItem('isDark') === null
      ? window.matchMedia('(prefers-color-scheme: dark)').matches
      : localStorage.getItem('isDark'),
  )
  const toggle = document.getElementById('is-dark')
  toggle.addEventListener('change', (ev) => {
    localStorage.setItem('isDark', ev.currentTarget.checked)
  })
  toggle.checked = isDark
  toggle.dispatchEvent(new Event('change'))

  document.getElementById('theme-selector').addEventListener('change', (ev) => {
    document.documentElement.classList.value = ev.currentTarget.value
  })
})
